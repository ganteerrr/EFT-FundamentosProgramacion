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
        opcion = int(input("Ingrese una opcion (1-6): "))

        if opcion <= 0  or opcion > 6:
            print("Ingrese una opcion valida (1-6)")
        
        return opcion

    except ValueError:
        print("Ingrese una opcion valida (1-6)")


def unidades_tipo(tipo,diccionario_arreglos,diccionario_bodega):

    total_unidades = 0

    for codigos_arreglos, arreglos in diccionario_arreglos.items():

        if arreglos[1] == tipo:

            for codigos_bodega, bodega in diccionario_bodega.items():

                if codigos_arreglos == codigos_bodega:

                    total_unidades += bodega[1]


    print(f"El total de unidades de arreglos de {tipo} es {total_unidades}")


def busqueda_precio(p_min,p_max,diccionario_arreglos,diccionario_bodegas):
    
    

    lista_total_arreglos = []

    
    
    for codigos_bodega, bodega in diccionario_bodegas.items():
        
        precio = bodega[0]
        

        if p_min <= precio and p_max >= precio and bodega[1] > 0:

            for codigos_arreglos, arreglos in diccionario_arreglos.items():
                if codigos_bodega == codigos_arreglos:

                    lista_total_arreglos.append(f"{arreglos[0]}--{codigos_arreglos}")


    if len(lista_total_arreglos) > 0:   
        lista_total_arreglos.sort()

        for arreglos in lista_total_arreglos:   
            print(arreglos)

    else:
        print("No hay arreglos en ese rango de precios")


def buscar_codigo(codigo_buscado,diccionario_arreglos):

    for codigo in diccionario_arreglos.keys():
        if codigo == codigo_buscado:
            return True
    
    return False

def actualizar_precio(codigo,nuevo_precio,diccionario_bodega):

    existe = buscar_codigo(codigo,diccionario_bodega)

    if existe == True:
        diccionario_bodega[codigo][0] = int(nuevo_precio)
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

    if tamaño == "S" or tamaño == "M"  or tamaño == "L":
        return True
    
    else:
        return False

def validarTarjeta(incluye_tarjeta):

    if incluye_tarjeta == "s" or incluye_tarjeta == "n":
        return True
    
    else:
        return False
    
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
        return False
    
    return True

def validarUnidades(unidades):
    try:
        unidades = int(unidades)
    except ValueError:
        return False
    if unidades < 0:
        return False
    
    return True

def agregar_arreglo(codigo, nombre, tipo, color_principal, tamaño,incluye_tarjeta, temporada, precio, unidades,diccionario_arreglos,diccionario_bodega):

    codigo_existe = buscar_codigo(codigo,diccionario_arreglos)
    if codigo_existe == True:
        return False
    
    else:
        diccionario_arreglos[codigo] = [nombre,tipo,color_principal,tamaño,incluye_tarjeta,temporada]
        diccionario_bodega[codigo] = [int(precio),int(unidades)]

        return True

def eliminar_arreglo(codigo,diccionario_arreglos,diccionario_bodega):

    verificar_existencia = buscar_codigo(codigo,diccionario_arreglos)

    if verificar_existencia == True:
        del diccionario_arreglos[codigo]
        del diccionario_bodega[codigo]
        return True
    else:
        return False

########################################################Menu Principal###################################################################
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
    
    ############## AQUI SERIA EL PRIMER COMMIT############## Primera Opcion y Menu listas
    if seleccionarOpcion == 1:
        tipo_buscar = input("Ingresa el arreglo a buscar: ").lower()

        unidades_tipo(tipo_buscar,arreglos,bodega)


    ############################# SEGUNDO COMMIT######################### MENU DE BUSQUEDA DE RANGO MNIIMO Y FUNCIONAL REALIZADO CORRECTAMENTE
    elif seleccionarOpcion ==2:
        while True:
            try:
                p_min = int(input("Ingresa el rango de busqueda minimo: "))

                p_max = int(input("Ingresa el rango de busqueda maximo: "))

                if p_min < 0 or p_max < 0:
                    print("Estos valores deben ser mayor o iguales a 0")

                elif p_min > p_max:
                    print("El precio minimo buscado no puede ser mayor que el maximo")

                else:
                    busqueda_precio(p_min,p_max,arreglos,bodega)
                    break

            except ValueError:
                print("Ingresa un valor entero")

    
    elif seleccionarOpcion == 3:
        while True:
            codigo_arreglo = input("Ingresa el codigo del arreglo a actualizar: ").upper()

            while True:
                try:
                    nuevo_precio = int(input("Ingresa el nuevo precio"))

                    if nuevo_precio <= 0: 
                        print("Debe ser un valor entero positivo")
                    
                    else:
                        break
                
                except ValueError:
                        print("Ingresa un valor entero")

            retorna = actualizar_precio(codigo_arreglo,nuevo_precio,bodega)

            if retorna == True:
                print("Precio Actualizado")

            else:
                print("El codigo no existe")

            actualizar_nuevamente = input("Desea actualizar otro precio (s/n)").strip().lower()

            if actualizar_nuevamente == 'n':
                break
    
    
    elif seleccionarOpcion == 4:
        
        
        codigo = input("Ingresa el codigo: ").upper()
        
        nombre = input("Ingresa el nombre: ")

        tipo = input("Ingresa el tipo: ").lower()

        color_principal = input("Ingresa el color principal: ")

        tamaño = input("Ingresa el tamaño (S-M-L)").upper()

        incluye_tarjeta = input("Incluye tarjeta? (s/n): ").lower()

        temporada = input("La temporada del arreglo: ")

        precio = input("Ingrese el precio: ")

        unidades = input("Ingrese unidades: ")

        errores = []
        if not validarCodigo(codigo):
            errores.append("El codigo: No vacío ni solo espacios en blanco, y que no exista ya en los diccionarios")
            

        if not validarNombre(nombre):
            errores.append("Nombre: No vacío ni solo espacios en blanco")
            

        if not validarTipo(tipo):
            errores.append("Tipo: No vacío ni solo espacios en blanco")
            

        if not validarColor(color_principal):
            errores.append("color: No vacío ni solo espacios en blanco")
             

        if not validarTamaño(tamaño):
            errores.append(" tamaño -Debe ser exactamente S-M-L")
            

        if not validarTarjeta(incluye_tarjeta):
            errores.append(" tarjeta - Debe ser s o n")
        

        if not validarTemporada(temporada):
            errores.append(" temporada - No vacío ni solo espacios en blanco")    
            

        if not validarPrecio(precio):
            errores.append("precio - Debe ser un numero entero mayor a 0")
             

        if not validarUnidades(unidades):
            errores.append("unidades - Debe ser un numero entero mayor o igual a cero")
            
        if len(errores) > 0:
            print("----Errores de validacion----")
            for error in errores:
                print(f"{error}")
            
            continue


        arreglo_agregado = agregar_arreglo(codigo, nombre, tipo, color_principal, tamaño,incluye_tarjeta =="s", temporada, precio, unidades,arreglos,bodega)

        if arreglo_agregado == True:
            print("Arreglo agregado")

        else:
            print("El arreglo ya existe")

        
        

    elif seleccionarOpcion == 5:
        codigo_eliminar = input("Ingresa el codigo a eliminar").upper()

        retorno = eliminar_arreglo(codigo_eliminar,arreglos,bodega)

        if retorno == True:
            print("La operacion fue exitosa")

        else:
            print("El codigo no existe")

    elif seleccionarOpcion == 6:
        print("Programa finalizado")
        break