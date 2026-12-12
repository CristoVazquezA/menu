import socket
import sys


def resolver_subdominio(subdomain, target):
    dominio = subdomain + "." + target
    try:
        resultado = socket.gethostbyname_ex(dominio)
        print(f"[+]Subdominio encontrado: {dominio}")
        print(f"    Dirección IP: {resultado[2]}")
    except socket.gaierror:
        print(f"[-]No se encontró el dominio: {dominio}")


def main():
    target = input("Ingrese el dominio objetivo (sin http:// o https://): ").strip()
    if not target:
        print("[-]No se proporcionó un dominio.")
        return

    otra = "s"
    while otra in ("s", "si", "sí"):
        subdomain = input("\nIngrese un subdominio: ").strip()
        if subdomain:
            resolver_subdominio(subdomain, target)
        else:
            print("[-]No se proporcionó un subdominio.")

        # Pregunta si quiere probar otro subdominio (repite hasta recibir una respuesta válida)
        while True:
            otra = input("¿Desea añadir otro subdominio? (s/n): ").strip().lower()
            if otra in ("s", "si", "sí", "n", "no"):
                break
            print("Respuesta no válida, escriba 's' o 'n'.")
    # Al salir del while, main() termina y se regresa al menú principal


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nPrograma interrumpido por el usuario.")