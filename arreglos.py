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
        opcion = int(input("Ingrese una opcion 1-6: "))

        if opcion <= 0 or opcion > 6:
            print("Ingrese una opcion valida (1-6)")
        
        return opcion
    except ValueError:
        print("Ingrese una opcion valida (1-6)")




def unidades_tipo(tipo,diccionario_arreglos,diccionario_bodegas):

    tipo = tipo.strip().lower()
    arreglos_total = 0
    for codigo_arreglos,arreglos in diccionario_arreglos.items():
        if arreglos[1] == tipo:

            for codigo_bodega,bodega in diccionario_bodegas.items():
                if codigo_arreglos == codigo_bodega:
                    arreglos_total += bodega[1]
                    break

    print(f"El tipo de arreglo es {tipo} y los total de arreglos son {arreglos_total}")

def busqueda_precio(p_min,p_max,diccionario_bodega,diccionario_arreglos):
    lista_arreglos_rango = []
    
    for codigo,arreglo_bodega in diccionario_bodega.items():
        
        precio = arreglo_bodega[0]
        
        if precio >= p_min and precio <= p_max and arreglo_bodega[1] > 0:
            
            for codigo_arreglo,arreglos in diccionario_arreglos.items():
                
                if codigo_arreglo == codigo: 
                    lista_arreglos_rango.append(f"{arreglos[0]}--{codigo_arreglo}")

                    break

    if len(lista_arreglos_rango) > 0:
        
        lista_arreglos_rango.sort

        for arreglos in (lista_arreglos_rango):
            print(arreglos)


def buscar_codigo(codigo_buscado,diccionario_arreglo):
    
    for codigo in diccionario_arreglo.keys():
        if codigo_buscado == codigo:
            return True
    
    return False


def actualizar_precio(codigo,nuevo_precio,diccionario_bodega):

    nuevo_precio = int(nuevo_precio)

    codigo_encontrado = buscar_codigo(codigo,diccionario_bodega)

    if codigo_encontrado == True:
        diccionario_bodega[codigo][0] = nuevo_precio
        return True
    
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

    if tamaño == 'S' or tamaño == 'M' or tamaño == 'L':
        return True
    
    return False


def validarTarjeta(tarjeta):

    if tarjeta == "s" or tarjeta == "n":
        return True
    
    return False

def validarTemporada(temporada):
    if temporada.strip() == "":
        return False
    
    return True

def validarPrecio(precio):
    precio = int(precio)
    if precio <= 0:
        return False
    
    return True
    

def validarUnidades(unidades):
    unidades = int(unidades)
    if unidades < 0:
        return False
    
    return True
            
def agregar_arreglo(codigo, nombre, tipo, color_principal, tamaño, incluye_tarjeta, temporada, precio, unidades,diccionario_arreglos,diccionario_bodega):

    existe = buscar_codigo(codigo,diccionario_arreglos)

    if existe == True:
        return False
    else:

        diccionario_arreglos[codigo] = [nombre,tipo,color_principal,tamaño,incluye_tarjeta == "s",temporada]

        diccionario_bodega[codigo] = [int(precio),int(unidades)]
        return True


def eliminar_arreglo(codigo,diccionario_arreglos,diccionario_bodega):

    codigo_existe = buscar_codigo(codigo,diccionario_arreglos)
    
    if codigo_existe == True:
        
        del diccionario_arreglos[codigo]

        del diccionario_bodega[codigo]

        return True
    else:
        return False
             
##################Menu principal###########################
arreglos = {
    'FLO1': ['Ramo Primavera', 'ramo', 'rosado', 'M', True,'primavera'],
    'FLO2': ['Caja Elegante', 'caja', 'blanco', 'L', True, 'todo año'],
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
        tipo_buscar = input("Ingrese el  tipo de arreglo a buscar: ")


        unidades_tipo(tipo_buscar,arreglos,bodega)

    elif seleccionarOpcion == 2:
        
        
            try:
                
                rango_minimo = int(input("Ingrese el precio minimo: "))
                rango_maximo = int(input("Ingrese el precio maximo: "))

                if rango_minimo <= 0 or rango_maximo <= 0:
                    print("estos valores deben ser mayores o iguales a cero")
                
                elif rango_minimo > rango_maximo:
                    print("el rango minimo no puede ser mayor al rango maximo")
                
                else:
                    busqueda_precio(rango_minimo,rango_maximo,bodega,arreglos)

            except ValueError:
                print("Debe ingresar valores enteros")


    elif seleccionarOpcion == 3:
            while True:
                codigo_arreglo = input("Ingresa el codigo del arreglo: ").upper()
                while True:
                    try:
                        nuevo_precio = int(input("Ingresa el nuevo precio: "))
                        
                        if nuevo_precio <= 0:
                            print("Ingrese un numero entero positivo")
                        else:
                            break
                    except ValueError:
                        print("Ingrese un numero entero")

                
                
                retorna = actualizar_precio(codigo_arreglo,nuevo_precio,bodega)

                if retorna == True:
                    print("Precio actualizado")

                else:
                    print("El codigo no existe")

                
                intente_nuevamente = input("¿Desea actualizarotro precio (s/n)?").lower()

                if intente_nuevamente == 'n':
                    break

    elif seleccionarOpcion == 4:
        while True:
            codigo = input("Ingresa el codigo del arreglo: ")

            nombre = input("Ingresa el nombre del arreglo: ")

            tipo = input("Ingresa el tipo del arreglo: ")

            color_principal = input("Ingresa el tipo de color del arreglo: ")

            tamaño = input("Ingresa el tamaño (S,M,L)")

            incluye_tarjeta = input("Ingresa si incluye tarjeta (s/n)").lower()

            temporada = input("Ingresa la temporada del arreglo: ")

            precio = input("Ingresa el precio del arreglo")

            unidades = input("Unidades del arreglo")

            if not validarCodigo(codigo):
                print("No vacío ni solo espacios en blanco, y que no exista ya en los diccionarios")
                continue

            if not validarNombre(nombre):
                print("No vacío ni solo espacios en blanco")
                continue

            if not validarTipo(tipo):
                print("No vacío ni solo espacios en blanco")
                continue
            if not validarColor(color_principal):
                print("No vacío ni solo espacios en blanco")
                continue
            if not validarTamaño(tamaño):
                print("Debe ser exactamente 'S', 'M' o 'L'")
                continue
            if not validarTarjeta(incluye_tarjeta):
                print("error ingresa (s o n)")
                continue

            if not validarTemporada(temporada):
                print("No vacío ni solo espacios en blanco")
                continue
            if not validarPrecio(precio):
                print("Número entero mayor que cero")
                continue
            if not validarUnidades(unidades):
                print("Número entero mayor o igual a cero")
                continue
            

            
           
            arreglo_agregado = agregar_arreglo(codigo, nombre, tipo, color_principal, tamaño, incluye_tarjeta, temporada, precio, unidades,arreglos,bodega)                   
            

            if arreglo_agregado == False:
                print("El codigo ya existia")

            else:
                print("El arreglo ha sido agregado correctamente")
                
                
    elif seleccionarOpcion == 5:

        codigo_eliminar = input("Ingresa el codigo a eliminar").upper()

        codigo_eliminado = eliminar_arreglo(codigo_eliminar,arreglos,bodega)
        
        if codigo_eliminado == True:
            print("Arreglo eliminado")

        else:
            print("El codigo no existe")



    elif seleccionarOpcion == 6:
        print("Programa finalizado.")
        break             
                    
        







        







