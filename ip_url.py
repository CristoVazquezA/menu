#este es script regresa la direccion ip de una url
import socket #Este módulo proporciona acceso a la interfaz BSD socket.
import sys #es un módulo integrado dentro de Python que proporciona funciones y variables específicas del sistema.


def obtener_ip_url():
    input_url = input("Ingrese la URL (sin http:// o https://): ").strip()
    try:
        ip = socket.gethostbyname(input_url)
        print(f'La dirección IP de {input_url} es: {ip}')
    except socket.gaierror:
        print(f'No se pudo obtener la dirección IP de {input_url}.')
    except Exception as e:
        print(f'Ocurrió un error: {e}')

def main():
    otra = "s"
    while otra in ("s", "si", "sí"):
        obtener_ip_url()
        # Pregunta si quiere añadir otra URL (repite hasta recibir una respuesta válida)
        while True:
            otra = input("¿Desea añadir otra URL? (s/n): ").strip().lower()
            if otra in ("s", "si", "sí", "n", "no"):
                break
            print("Respuesta no válida, escriba 's' o 'n'.")
    # Al salir del while, main() termina y se regresa al menú principal

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nPrograma interrumpido por el usuario.")