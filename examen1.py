def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Total de reproducciones por plataforma")
    print("2. Búsqueda de series por rango de vistas")
    print("3. Actualizar precio de arriendo")
    print("4. Agregar nueva serie")
    print("5. Eliminar serie")
    print("6. Salir")




def seleccionarOpcion():
    try:
        opcion = int(input("Ingrese la opcion 1-6"))

        if opcion <= 0 or opcion > 6:
            print("Ingrese una opcion valida 1-6")
        else:
            return opcion
    except ValueError:
        print("Ingrese una opcion valida 1-6")


def validarCodigo(codigo,lista):
    if codigo.strip() == "":
        return False
    
    for codigos in lista:
        if codigos['codigo'] == codigo:
            return False
        
    return True

def validarTitulo(titulo):
    if titulo.strip() == "":
        return False
    
    return True


def validarPlataforma(plataforma):
    if plataforma.strip() == "":
        return False
    
    return True


def validarGenero(genero):
    if genero.strip() == "":
        return False
    
    return True

def validarClasificacion(clasificacion):

    if clasificacion == "TEEN" or clasificacion == "18+":
        return True
    
    return False

def validarOriginal(original):

    if original == "s":
        original = True
    elif original == "n":
        original = False

    return False

def validarPrecio(precio):

    precio = int(precio)

    if precio < 0:
        return False
    
    return True

def validarReproducciones(reproducciones):
    
    reproducciones = int(reproducciones)

    if reproducciones < 0:
        return False
    
    return True



    




listaSeries = []



################################ Menu#################


while True:
    mostrarMenu()

    opcion = seleccionarOpcion()

    if opcion == 4:
        codigo = input("Ingrese el codigo de la pelicula a agregar")

        titulo = input("Ingresa el nombre de la serie")

        plataforma = input("Ingresa la plataforma original en la que se transmite")

        genero = input("Ingrese el genero de la produccion")

        clasificacion = input("Ingrese clasificacion de edad (TEEN OR 18+)")

        original = input("Indica si es produccion original (S/N)")

        ####################Metricas########################
        precio_arriendo = input("Ingresa el precio del arriendo")
        
        reproducciones = input("Ingrese cantidad de vistas")

        codigoValidado = validarCodigo(codigo)

        tituloValidado = validarTitulo(titulo)

        plataformaValidada = validarPlataforma(plataforma)

        generoValidado = validarGenero(genero)

        clasificacionValidada = validarClasificacion(clasificacion)

        originalValidada = validarOriginal(original)


        precioValidado = validarPrecio(precio_arriendo)

        reproducciones = validarReproducciones(reproducciones)


        if codigoValidado == True and tituloValidado == True and plataformaValidada == True and generoValidado == True and clasificacionValidada == True and originalValidada == True:

            agregar_serie = {'codigo':codigo,
                             'titulo':titulo,
                             'plataforma':plataforma,
                             'genero':genero,
                             'clasificacion':clasificacion,
                             'original':original
                    
                             }








    

