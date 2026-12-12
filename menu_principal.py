import dns
import ip_url
import subdominios
import banner
opc = ""
while opc != "6":

    print("Sistema para prueba de seguridad e informatica")
    print("Desarrollado por Cristo Vazquez")
    print("1.Obtener la ip de una url \n2.subdominios \n3.dns \n4.banner grabbing \n5.opcion \n6.salir")
    opc = input("seleccione una opcion: ")
    if opc == "1": ip_url.main()
    elif opc == "2": subdominios.main()
    elif opc == "3": dns.main()
    elif opc == "4": banner.main()
    elif opc == "5": print("opcion 5")
    elif opc == "6": print("saliendo del sistema")
    else: print("opcion no valida")
print("Gracias por usar el sistema")