# Este script obtiene el banner que un servicio de red muestra en un puerto abierto (banner grabbing).
import socket  # Permite crear la conexión TCP con el servidor.
import ssl  # Permite conectarse a puertos cifrados (HTTPS).
import sys  # Se usa para salir del programa con Ctrl+C.

PUERTOS_HTTP = (80, 8000, 8080, 8888)
PUERTOS_HTTPS = (443, 8443)
TIMEOUT = 5  # Segundos de espera máxima por conexión/respuesta.


def obtener_banner(host, puerto):
    """Se conecta a host:puerto y devuelve el texto que responde el servicio."""
    conexion = socket.create_connection((host, puerto), timeout=TIMEOUT)
    try:
        # En puertos HTTPS se envuelve la conexión con SSL/TLS.
        # No se valida el certificado porque solo se busca leer el banner.
        if puerto in PUERTOS_HTTPS:
            contexto = ssl.create_default_context()
            contexto.check_hostname = False
            contexto.verify_mode = ssl.CERT_NONE
            conexion = contexto.wrap_socket(conexion, server_hostname=host)
        conexion.settimeout(TIMEOUT)

        # Los servicios web esperan una petición; se envía un HEAD para obtener solo los encabezados.
        if puerto in PUERTOS_HTTP or puerto in PUERTOS_HTTPS:
            peticion = f"HEAD / HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
            conexion.sendall(peticion.encode())

        datos = b""
        try:
            datos = conexion.recv(4096)
            # Si el servicio no habló primero (por ejemplo, un puerto desconocido), se manda un salto de línea.
            if not datos:
                conexion.sendall(b"\r\n")
                datos = conexion.recv(4096)
        except socket.timeout:
            pass
        return datos.decode("utf-8", errors="replace").strip()
    finally:
        conexion.close()


def mostrar_banner(host, puerto):
    try:
        banner = obtener_banner(host, puerto)
    except socket.gaierror:
        print(f"[-]No se pudo resolver el host: {host}")
        return
    except ConnectionRefusedError:
        print(f"[-]El puerto {puerto} está cerrado en {host}")
        return
    except (socket.timeout, TimeoutError):
        print(f"[-]Tiempo agotado al conectar con {host}:{puerto}")
        return
    except (OSError, ssl.SSLError) as e:
        print(f"[-]Error al conectar con {host}:{puerto}: {e}")
        return

    if not banner:
        print(f"[-]{host}:{puerto} está abierto pero no devolvió ningún banner")
        return

    print(f"[+]Banner obtenido de {host}:{puerto}")
    for linea in banner.splitlines():
        print(f"    {linea}")


def pedir_puerto():
    while True:
        valor = input("[+]Ingrese el puerto (Enter = 80): ").strip()
        if not valor:
            return 80
        if valor.isdigit() and 1 <= int(valor) <= 65535:
            return int(valor)
        print("[-]Puerto no válido, escriba un número entre 1 y 65535.")


def main():
    print("Banner grabbing - Aviso: use esta herramienta solo en sistemas propios o con autorización expresa.")
    host = input("[+]Ingrese el host o IP objetivo (sin http:// o https://): ").strip()
    if not host:
        print("[-]No se proporcionó un host.")
        return

    otra = "s"
    while otra in ("s", "si", "sí"):
        puerto = pedir_puerto()
        mostrar_banner(host, puerto)

        # Pregunta si quiere probar otro puerto (repite hasta recibir una respuesta válida)
        while True:
            otra = input("¿Desea probar otro puerto? (s/n): ").strip().lower()
            if otra in ("s", "si", "sí", "n", "no"):
                break
            print("Respuesta no válida, escriba 's' o 'n'.")
    # Al salir del while, main() termina y se regresa al menú principal


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nPrograma interrumpido por el usuario.")
