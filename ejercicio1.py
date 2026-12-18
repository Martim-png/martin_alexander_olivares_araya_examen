
herramientas = {
    "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
    "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
    "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
    "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
    "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
    "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True]
}

bodega = {
    "H001": [89990, 8],
    "H002": [12990, 15],
    "H003": [149990, 3],
    "H004": [199990, 0],
    "H005": [34990, 6],
    "H006": [79990, 4]
}


def menu():
    print("\n ========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoria")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Ingrese opción: "))
            if opcion < 1 or opcion > 6:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcion

def unidades_categoria(herramientas, bodega, categoria):
    totalUnidades = 0
    categoria = categoria.casefold()

    for codigoHerramienta, datosHerramienta in herramientas.items():
        if datosHerramienta[1].casefold() == categoria:
            totalUnidades += bodega[codigoHerramienta][1]

    print("El total de unidades disponibles es:", totalUnidades)

def busqueda_precio(herramientas, bodega, p_min, p_max):
    resultadosHerramientas = []

    for codigoHerramienta, datosBodega in bodega.items():
        precio = datosBodega[0]
        unidadesDisponibles = datosBodega[1]

        if p_min <= precio <= p_max and unidadesDisponibles != 0:
            nombreHerramienta = herramientas[codigoHerramienta][0]
            resultadosHerramientas.append(nombreHerramienta + "--" + codigoHerramienta)

    resultadosHerramientas.sort()

    if len(resultadosHerramientas) > 0:
        print("Las herramientas encontradas son:", resultadosHerramientas)
    else:
        print("No hay herramientas en ese rango de precios.")

def leer_rango_precios():
    continuar = True

    while continuar:
        try:
            precioMinimo = int(input("Ingrese precio mínimo: "))
            precioMaximo = int(input("Ingrese precio máximo: "))

            if precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:
                print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
            else:
                continuar = False

        except ValueError:
            print("Debe ingresar valores enteros")

    return precioMinimo, precioMaximo

def buscar_codigo(diccionario, codigo):
    for codigoHerramienta in diccionario:
        if codigoHerramienta == codigo:
            return True

    return False

def actualizar_precio(bodega, codigo, nuevoPrecio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevoPrecio
        return True
    else:
        return False

def opcion_actualizar_precio(bodega):
    codigo = input("Ingrese código: ").upper()
    while not validar_texto(codigo):
        print("El código no puede estar vacío.")
        codigo = input("Ingrese código: ").upper()
    if buscar_codigo(bodega, codigo):
        precioValido = False
        while not precioValido:
            try:
                nuevoPrecio = int(input("Ingrese nuevo precio: "))
                if nuevoPrecio > 0:
                    precioValido = True
                else:
                    print("El precio debe ser mayor que cero.")
            except ValueError:
                print("Debe ingresar un número entero.")
        if actualizar_precio(bodega, codigo, nuevoPrecio):
            print("Precio actualizado")
        else:
            print("El código no existe")
    else:
        print("El código no existe")

def validar_texto(dato):
    if dato.strip() != "":
        return True
    else:
        return False

def validar_es_electrica(dato):
    if dato.upper() == "S" or dato.upper() == "N":
        return True
    else:
        return False

def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False

def validar_unidades(unidades):
    if unidades >= 0:
        return True
    else:
        return False

def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
    if buscar_codigo(herramientas, codigo) or buscar_codigo(bodega, codigo):
        return False

    herramientas[codigo] = [nombre, categoria, subcategoria, marca, pais_origen, es_electrica]
    bodega[codigo] = [precio, unidades]

    return True


def opcion_agregar_herramienta(herramientas, bodega):
    codigo = input("Ingrese código: ").upper()

    while not validar_texto(codigo):
        print("El código no puede estar vacío.")
        codigo = input("Ingrese código: ").upper()
    nombre = input("Ingrese nombre: ")

    while not validar_texto(nombre) or len(nombre.strip()) < 2:
        print("El nombre debe tener al menos 2 caracteres.")
        nombre = input("Ingrese nombre: ")
    categoria = input("Ingrese categoría: ")

    while not validar_texto(categoria):
        print("La categoría no puede estar vacía.")
        categoria = input("Ingrese categoría: ")
    subcategoria = input("Ingrese subcategoría: ")

    while not validar_texto(subcategoria):
        print("La subcategoría no puede estar vacía.")
        subcategoria = input("Ingrese subcategoría: ")
    marca = input("Ingrese marca: ")

    while not validar_texto(marca):
        print("La marca no puede estar vacía.")
        marca = input("Ingrese marca: ")
    paisOrigen = input("Ingrese país de origen: ")

    while not validar_texto(paisOrigen):
        print("El país de origen no puede estar vacío.")
        paisOrigen = input("Ingrese país de origen: ")
    esElectrica = input("¿Es eléctrica? (S/N): ")

    while not validar_es_electrica(esElectrica):
        print("Debe ingresar S o N.")
        esElectrica = input("¿Es eléctrica? (S/N): ")
    precioValido = False

    while not precioValido:
        try:
            precio = int(input("Ingrese precio: "))
            if validar_precio(precio):
                precioValido = True
            else:
                print("El precio debe ser mayor que cero.")
        except ValueError:
            print("Debe ingresar un número entero.")

    unidadesValidas = False
    while not unidadesValidas:
        try:
            unidades = int(input("Ingrese unidades: "))
            if validar_unidades(unidades):
                unidadesValidas = True
            else:
                print("Las unidades deben ser mayores o iguales a cero.")
        except ValueError:
            print("Debe ingresar un número entero.")

    if esElectrica.upper() == "S":
        es_electrica = True
    else:
        es_electrica = False

    if agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, paisOrigen, es_electrica, precio, unidades):
        print("Herramienta agregada")
    else:
        print("El código ya existe")

def eliminar_herramienta(herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    else:
        return False

def opcion_eliminar_herramienta(herramientas, bodega):
    codigo = input("Ingrese código: ").upper()
    while not validar_texto(codigo):
        print("El código no puede estar vacío.")
        codigo = input("Ingrese código: ").upper()
    if eliminar_herramienta(herramientas, bodega, codigo):
        print("Herramienta eliminada")
    else:
        print("El código no existe")


opcion_menu = 0
while opcion_menu != 6:
    menu()
    opcion_menu = leer_opcion()

    match opcion_menu:
        case 1:
            categoria = input("Ingrese categoría: ")
            while not validar_texto(categoria):
                print("La categoría no puede estar vacía.")
                categoria = input("Ingrese categoría: ")
            unidades_categoria(herramientas, bodega, categoria)
        case 2:
            precioMinimo, precioMaximo = leer_rango_precios()
            busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo)
        case 3:
            opcion_actualizar_precio(bodega)
        case 4:
            opcion_agregar_herramienta(herramientas, bodega)
        case 5:
            opcion_eliminar_herramienta(herramientas, bodega)
        case 6:
            print("Programa finalizado.")
