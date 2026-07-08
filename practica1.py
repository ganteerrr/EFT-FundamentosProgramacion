def leeropcion():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
    print("=====================================")

    try:
        opcion = int(input("Ingrese la opcion (1-6)"))

        if opcion <= 0 or opcion > 6:
            print("Ingrese una opcion valida 1-6")
        
        return opcion
    except ValueError:
        print("Ingrese una opcion valida 1-6")


def unidades_tipo(tipo_arreglo,diccionario_arreglos,diccionario_bodega):


    total_unidades = 0
    for codigos, arreglos in diccionario_arreglos.items():
        if tipo_arreglo == arreglos[1]:

            for codigos_bodega,arreglos_bodega in diccionario_bodega.items():
                if codigos == codigos_bodega:
                    total_unidades += arreglos_bodega[1]

    print(f"El total acumulado de arreglos es: {total_unidades}")


def busqueda_precio(p_min,p_max,diccionario_bodega,diccionario_arreglos):

    lista_rango_precios = []

    

    for codigos,arreglos_bodega in diccionario_bodega.items():
        precio = arreglos_bodega[0]

        if precio >= p_min and precio <= p_max and arreglos_bodega[1] > 0:
            
            for codigos_arreglos, arreglos in diccionario_arreglos.items():
                if codigos == codigos_arreglos:
                    lista_rango_precios.append(f"{arreglos[0]}--{codigos_arreglos}")


    if len(lista_rango_precios) > 0:
        lista_rango_precios.sort()

        for arreglos in lista_rango_precios:
            print(arreglos)

    else:
        print("No hay arreglos en eserango de precios.")
            
def buscar_codigo(codigo_buscado,diccionario_arreglos):

    for codigos in diccionario_arreglos.keys():
        if codigo_buscado == codigos:
            return True
    
    return False

        

def actualizar_precio(codigo,nuevo_precio,diccionario_bodega):
    nuevo_precio = int(nuevo_precio)

    
    existe_codigo = buscar_codigo(codigo,diccionario_bodega)

    if existe_codigo == True:
        diccionario_bodega[codigo][0] = nuevo_precio
        return True
    else:
        return False
    

def validarCodigo(codigo):
    if codigo.strip() == "":
        return False
    
    return True

def validarNombre(nombre):
    if nombre.strip() == "":
        return False
    
    return True

def validarTipo(tipo):
    if tipo.strip() == "":
        return False
    
    return True


def validarColor(color_principal):
    if color_principal.strip() == "":
        return False
    
    return True


def validarTamaño(tamaño):
    
    if tamaño != "S" and tamaño != "M" and tamaño != "L":
        return False
    
    return True

def validarTarjeta(incluye_tarjeta):

    if incluye_tarjeta != "s" and incluye_tarjeta != "n":
        return False
    return True


def validarTemporada(temporada):

    if temporada.strip() == "":
        return False
    
    return True

def validarPrecio(precio):
    try:
        precio = int(precio)
    except ValueError:
        return False
    if precio <= 0:
        return  False
    
    return True

def validarUnidades(unidades):
    try:
        unidades = int(unidades)
    except ValueError:
        return False

    if unidades < 0:
        return False
    

    return True 

def agregarArreglo(codigo,nombre,tipo,color_principal,tamaño,incluye_tarjeta,temporada,precio,unidades,diccionario_bodega,diccionario_arreglos):

    for codigos in diccionario_arreglos.keys():
        if codigos == codigo:
            return False
    
    
    diccionario_arreglos[codigo] = [nombre,tipo,color_principal,tamaño,incluye_tarjeta == "s",temporada]

    diccionario_bodega[codigo]= [int(precio),int(unidades)]

    return True

def eliminarArreglo(codigo,diccionario_arreglos,diccionario_bodega):

    codigo_existe = buscar_codigo(codigo,diccionario_arreglos)

    if codigo_existe == True:
        del diccionario_arreglos[codigo]
        del diccionario_bodega[codigo]
        return True
    else:
        return False

arreglos = {
    'FLO1': ['Ramo Primavera', 'ramo', 'rosado', 'M', True,'primavera'],
    'FLO2': ['Caja Elegante', 'caja', 'blanco', 'L', True, 'todoaño'],
    'FLO3': ['Ramo Solar', 'ramo', 'amarillo', 'S', False, 'verano'],
    'FLO4': ['Centro Mesa', 'centro', 'rojo', 'M', True, 'todo año'],
    'FLO5': ['Ramo Bosque', 'ramo', 'verde', 'L', False, 'otoño'],
    'FLO6': ['Caja Noche', 'caja', 'morado', 'M', True, 'invierno'],

}


bodega = {
    'FLO1': [15990, 8],
    'FLO2': [29990, 3],
    'FLO3': [9990, 12],
    'FLO4': [24990, 5],
    'FLO5': [19990, 0],
    'FLO6': [22990, 6],
}



while True:
    
    seleccionarOpcion = leeropcion()


    if seleccionarOpcion == 1:
        tipo_arreglo = input("ingresa el tipo de arreglo: ").lower()

        unidades_tipo(tipo_arreglo,arreglos,bodega)

    elif seleccionarOpcion == 2:
        try:
            
            p_min = int(input("Ingresa el rango de precio minimo: "))
           
            p_max = int(input("Ingresa el rango de precio maximo: "))

            if p_min < 0 and p_max < 0:
                print("Estos valores deben ser mayores o iguales a cero") 
            elif p_min > p_max:
                print("El rango minimo tiene que ser menor o igual al rango maximo")
            else:
                busqueda_precio(p_min,p_max,bodega,arreglos)

        
        except ValueError:
            print("Debe ingresar valores enteros")

    elif seleccionarOpcion == 3:
        while True:
            codigo_arreglo = input("Ingresa el codigo del arreglo: ").upper()
            while True:
                try:
                    nuevo_precio = int(input("ingresa el nuevo precio del arreglo: "))

                    if nuevo_precio <= 0:
                        print("El nuevo precio tiene que ser un numero entero positivo")
                    else:
                        break

                except ValueError:
                    print("Ingrese un valor entero")
                
            retorno = actualizar_precio(codigo_arreglo,nuevo_precio,bodega)
            
            if retorno == True:
                print("Precio actualizado")
            else:
                print("El codigo no existe")
            
            intente_nuevamente = input("¿Desea actualizar otro precio (s/n)?").lower()
            
            if intente_nuevamente == 'n':
                break
    
    elif seleccionarOpcion ==4:

        codigo = input("Ingresa el codigo del arreglo: ").upper()

        nombre = input("Ingresa el nombre del arreglo: ")

        tipo = input("Ingresa el tipo del arreglo: ")

        color_principal = input("Ingresa el color principal del arreglo: ")

        tamaño = input("Ingresa el tamaño del arreglo (S-M-L): ").upper()

        incluye_tarjeta = input("Incluye tarjeta? (s/n): ").lower()

        temporada = input("Ingresa la temporada del arreglo: ")

        precio = input("Ingresa el precio del arreglo: ")

        unidades = input("Ingresa unidades del producto: ")


        if not validarCodigo(codigo):
            print("No vacío ni solo espacios en blanco")
            continue
        
        elif not validarNombre(nombre):
            print("No vacío ni solo espacios en blanco")
            continue
        

        elif not validarTipo(tipo):
            print("No vacio ni solo espacios en blanco")
            continue

        elif not validarColor(color_principal):
            print("No vacío ni solo espacios en blanco")
            continue
        
        elif not validarTamaño(tamaño):
            print("El tamaño tiene que ser exactamente S-M-L")
            continue

        elif not validarTarjeta(incluye_tarjeta):
            print("Debe ser exactamente s o n")
            continue

        elif not validarTemporada(temporada):
            print("No vacio ni solo espacios en blanco")
            continue

        elif not validarPrecio(precio):
            print("Numero entero mayor a cero")
            continue

        elif not validarUnidades(unidades):
            print("Numero entero mayor o igual a cero")
            continue
        

        arreglo_agregado = agregarArreglo(codigo,nombre,tipo,color_principal,tamaño,incluye_tarjeta,temporada,precio,unidades,bodega,arreglos)

        if arreglo_agregado == True:
            print("Arreglo agregado")
            print(arreglos[codigo])

        else:
            print("El codigo ya existe")

    elif seleccionarOpcion == 5:
        codigo_eliminar = input("Ingresa el codigo a eliminar").upper()

        retorna = eliminarArreglo(codigo_eliminar,arreglos,bodega)

        if retorna == True:
            print("Arreglo eliminado")

        else:
            print("El codigo no existe")


    elif seleccionarOpcion == 6:
        print("Programa finalizado")
        break




                

            
        



