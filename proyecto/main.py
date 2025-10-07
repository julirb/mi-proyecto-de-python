listaAprendices = []

while True:
    print("\nBienvenido al listado de aprendices")
    print("***************************")

    print("1. Agregar un aprendiz al listado")
    print("2. Ver todos los aprendices del listado")
    print("3. Salir")

    opcion = input("\nDigita una opción: ")

    if opcion == '1':
        print("\n🏗 Comenzaremos a registrar un aprendiz nuevo : \n")

        diccionarioaprendices = {}

        diccionarioaprendices["id"] = input("Digita el ID del aprendiz: ")
        diccionarioaprendices["nombre"] = input("Digita el nombre del aprendiz: ")
        diccionarioaprendices["edad"] = input("Digita la edad del aprendiz: ")
        diccionarioaprendices["telefono"] = input("Digita el teléfono del aprendiz: ")

        listaAprendices.append(diccionarioaprendices)
        print("\n✅ Éxito agregando el aprendiz\n")

    elif opcion == '2':
        print("\n💾 Revisando nuestro listado \n")
        if len(listaAprendices) == 0:
            print("No hay aprendices registrados.\n")
        else:
            for idx, aprendiz in enumerate(listaAprendices, start=1):
                print(f"{idx}. ID: {aprendiz['id']}, Nombre: {aprendiz['nombre']}, Edad: {aprendiz['edad']}, Teléfono: {aprendiz['telefono']}")
            print("")  # Línea en blanco para separar

    elif opcion == '3':
        print("👋 Saliendo del programa. ¡Hasta luego!")
        break

    else:
        print("😅 Aún no contamos con esa opción. Intenta de nuevo.\n")




    
