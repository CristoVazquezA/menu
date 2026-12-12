import requests #Este módulo proporciona acceso a la interfaz de programación de aplicaciones (API) de la biblioteca requests.
import sys #Este módulo proporciona acceso a algunas variables utilizadas o mantenidas por el intérprete y a funciones que interactúan fuertemente con el intérprete.


def probar_subdominio(subdomain, target):
    for protocol in ["http://", "https://"]:
        url = protocol + subdomain + "." + target
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"[+]Subdominio encontrado: {url}")
            else:
                print(f"[-]{url} respondió con código {response.status_code}")
        except requests.RequestException:
            print(f"[-]{url} no responde")


def main():
    target = input("[+]Ingrese el dominio objetivo: ").strip() #strip() elimina los espacios en blanco al principio y al final de la cadena.
    if not target:
        print("[-]No se proporcionó un dominio.")
        return

    otra = "s"
    while otra in ("s", "si", "sí"):
        subdomain = input("\n[+]Ingrese un subdominio: ").strip()
        if subdomain:
            probar_subdominio(subdomain, target)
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