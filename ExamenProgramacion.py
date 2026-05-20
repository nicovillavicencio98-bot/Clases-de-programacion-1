"""

Sistema de estudiantes

"""
CANTIDAD = 30 

#Listas paralelas
legajos = [0] * CANTIDAD
nombres = [""] * CANTIDAD
generos = [""] * CANTIDAD
nota1 = [0] * CANTIDAD
nota2 = [0] * CANTIDAD
promedios = [0] * CANTIDAD

datos_cargados = False
promedios_calculados = False

#Validar numero entero
def es_numero(cadena):
    valido = True
    if len(cadena) == 0:
        valido = False
    for i in range(len(cadena)):
        codigo = ord(cadena[i])
        if codigo < 48 or codigo > 57:
            valido = False
    return valido

#Pedir legajo
def pedir_legajo():
    while True:
        dato = input("Ingrese legajo: ")
        if es_numero(dato) == True:
            return int(dato)
        else:
            print("Error. Debe ingresar un numero entero.")

#Pedir nombre.
def pedir_nombre():
    while True:
        nombre = input("Ingrese apellido y nombre: ")
        valido = True
        for i in range(len(nombre)):
            letra = nombre[i]
            codigo = ord(letra)
            if codigo >= 65 and codigo <= 90:pass
            elif codigo >= 97 and codigo <= 122:pass
            elif codigo == 32:pass
            else:
                valido = False
        if valido == True:
            return nombre
        else:
            print("Error. El nombre solo debe contener letras y espacios.")
                 
#Pedir genero.
def pedir_genero():
    while True:
        genero = input("Ingrese su genero [F/M/X]: ")
        if genero == "F" or genero == "M" or genero == "X" or \
           genero == "f" or genero == "m" or genero == "x":
            return genero
        else: 
            print("Error. El genero debe ser F,M o X.")

#Pedir nota.
def pedir_nota(mensaje):
    while True:
        dato = input(mensaje)
        if es_numero(dato) == True:
            nota = int(dato)
            if nota >= 1 and nota <= 10:
                return nota
        print("Error. Nota invalida, debe ser un numero entero entre 1 y 10.")

#Cargar datos.
def cargar_datos():
    for i in range(CANTIDAD):
        print("\nESTUDIANTES", i + 1)

        legajos[i] = pedir_legajo()
        nombres[i] = pedir_nombre()
        generos[i] = pedir_genero()
        nota1[i] = pedir_nota("Primer parcial:")
        nota2[i] = pedir_nota("Segundo parcial:")

    print("\nDatos cargados correctamente.")

#Mostrar un estudiante.
def mostrar_uno(i):

    print("\nLegajo:", legajos[i])
    print("Nombre:", nombres[i])
    print("Genero:", generos[i])
    print("Primer parcial:", nota1[i])
    print("Segundo parcial:", nota2[i])

    if promedios_calculados == True:

        print("Promedio:", promedios[i])

#Mostrar todos los estudiantes.
def mostrar_todos():
    for i in range(CANTIDAD):
        mostrar_uno(i)

#Calcular promedios.
def calcular_promedios():
    for i in range(CANTIDAD):
      promedios[i] = (nota1[i] + nota2[i]) / 2
    print("Promedios calculados.")

#Ordenar descendentemente por promedio.
def ordenar_desc():
    for i in range(CANTIDAD - 1):
        for j in range(i + 1, CANTIDAD):
            if promedios[i] < promedios [j]:
            
                promedios [i], promedios[j] = promedios[j], promedios[i]
                legajos[i], legajos[j] = legajos[j], legajos[i]
                nombres[i], nombres[j] = nombres[j], nombres[i]
                generos[i], generos[j] = generos[j], generos[i]
                nota1[i], nota1[j] = nota1[j], nota1[i]
                nota2[i], nota2[j] = nota2[j], nota2[i]
                
#Menu.
while True:

    print("\nMENU")
    print("1 - Cargar datos")
    print("2 - Mostrar estudiantes")
    print("3 - Calcular promedios")
    print("4 - Mostrar ordenados por promedio DESC")
    print("5 - Salir")

    Opcion = input("Ingrese opcion:")

    #OPCION 1
    if Opcion == "1":
        cargar_datos()
        datos_cargados = True

    #OPCION 2
    elif Opcion == "2":
        if datos_cargados == True:
            mostrar_todos()
        else:
            print("Primero cargue los datos.")

    #OPCION 3
    elif Opcion == "3":
        if datos_cargados == True:
            calcular_promedios()
            promedios_calculados = True
        else:
            print("Primero cargue los datos.")

    #OPCION 4
    elif Opcion == "4":
        if promedios_calculados == True:
            ordenar_desc()
            mostrar_todos()
        else:
            print("Primero calcule los promedios.")

    #OPCION 5
    elif Opcion == "5":
        print("Fin del programa.")
        break
    else:
        print("Opcion invalida.")
    



            