#PROGRAMA PARA UNA TIENDA DE ROPA "STYLE SHOP"
#FUNCIONES GENERALES "MENU"

def mostrar_menu():
    print("\n **** MENÚ PRINCIPAL ****")
    print("1. Unidades por categoria.")
    print("2. Búsqueda de prendas por rango de precios. ")
    print("3. Actualizar precio de prenda.")
    print("4. Agregar prenda.")
    print("5. Eliminar prenda.")
    print("6. Salir.")

def leer_opcion():
    opcion_valida = False
    opcion = 0

    while opcion_valida == False:
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion >= 1 and opcion <= 6:
                opcion_valida = True
            else:
                print("Error, debe seleccionar una opción válida.")
        except ValueError:
            print("Error: debe seleccionar una opción válida.")
            return opcion

def obtener_codigo_real(codigo, bodega):
    codigo_buscado = codigo.strip().upper()

    for codigo_guardado in bodega:
        if codigo_guardado.upper()== codigo_buscado:
         return codigo_guardado
    return None
                
#DEFINIMOS OPCION 1: UNIDADES POR CATEGORIA
def unidades_categoria(categoria, prendas, bodega):
    total_unidades = 0
    categoria_buscada = categoria.strip().lower()

    for codigo in prendas:
        categoria_prenda = prendas[codigo][1].strip().lower()

        if categoria_prenda == categoria_buscada:         
            if codigo in bodega:
                total_unidades = total_unidades + bodega[codigo][1]
                print("\n El total de unidades disponibles es: ", total_unidades)

#DEFINIMOS OPCION 2: BUSQUEDA DE PRENDAS POR RANGO DE PRECIO
def busqueda_precio(precio_minimo, precio_maximo, bodega):
    resultados = []

    for codigo in bodega:
        precio= bodega[codigo][0]
        unidades = bodega[codigo][1]

        if precio >= precio_minimo and precio <= precio_maximo and unidades != 0:
            if codigo in prendas:
                nombre = prendas[codigo][0]
                resultados.append(nombre + "--" + codigo)

                resultados.sort()

                if len(resultados) == 0:
                    print("\n No hay prendas en ese rango de precios. ")
                else:
                    print("\n Las prendas encontradas son: ", resultados)

#DEFINIMOS OPCION 3: ACTUALIZAR PRECIO DE PRENDA
def buscar_codigo(codigo, bodega):
    codigo_real = obtener_codigo_real(codigo, bodega)

    if codigo_real is not None:
        return True
    else:
        return False

def actualizar_precio(codigo, nuevo_precio, bodega):

    if codigo_real is not None:
        bodega[codigo_real][0] = nuevo_precio
        return True
    else:
        return False
    
#VALIDACIONES PARA OPCION 4: AGREGAR PRENDA
def validar_codigo(codigo):
    if codigo.strip() != "":
        return True
    else:
        return False

def validar_nombre(nombre):
    if nombre.strip() != "":
        return True
    else:
        return False

def validar_categoria(categoria):
    if categoria.strip() != "":
        return True
    else:
        return False

def validar_talla(talla):
    if talla.strip() != "":
        return True
    else:
        return False

def validar_color(color):
    if color.strip() !="":
        return True
    else:
        return False

def validar_material(material):
    if material.strip() != "" :
        return True
    else: 
        return False

def validar_es_unisex(es_unisex):
    respuesta = es_unisex.strip().lower()
    if respuesta == "si" or respuesta == "no":
        return True
    else:
        return False

def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False

def validar_unidades(unidades):
    if unidades >=0:
        return True
    else:
        return False

def agregar_prenda (codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega):
    if buscar_codigo(codigo, bodega) == True:
        return False

    codigo_nuevo = codigo.strip().upper()

    prendas[codigo_nuevo] = [
        nombre.strip(),
        categoria.strip(),
        talla.strip(),
        color.strip(),
        material.strip(),
        es_unisex
    ]
    bodega[codigo_nuevo] = [precio, unidades]
    return True

#DEFINIMOS OPCION 5: ELIMINAR PRENDA
def eliminar_prenda(codigo, prendas, bodega):
    codigo_real = obtener_codigo_real(codigo, bodega)
    if codigo_real is not None:
        del bodega[codigo_real]

        if codigo_real in prendas:
            del prendas[codigo_real]
            return True
        else:
            return False

#ESTE ES EL PROGRAMA PRINCIPAL:
def main():
    prendas = {
        "S001": ["Polera Basica", "polera", "M", "negro", "algodon", True],
        "S002": ["Jeans Slim", "pantalon", "L", "azul", "denim", False],
        "S003": ["Chaqueta Urban", "chaqueta", "M", "gris", "poliester", True],
        "S004": ["Vestido Sol", "vestido", "S", "rojo", "lino", False],
        "S005": ["Poleron Coxy", "poleron", "XL", "verde", "algodon", True],
        "S006": ["Camisa Formal", "camisa", "M", "blanco", "algodon", False],

    }                                        
    bodega = {
            "S001": [7990, 12],
            "S002": [19990, 0],
            "S003": [29990, 3],
            "S004": [24990, 6],
            "S005": [17990, 8],
            "S006": [14990, 2],
         }
    continuar_programa = True
    while continuar_programa == True:
        mostrar_menu()
        opcion = leer_opcion()

        #OPCION 1: UNIDADES POR CATEGORIA
        if opcion == 1:
            categoria = input("\n Ingrese la categoria a consultar: ")
            if validar_categoria(categoria) == True:
                unidades_categoria(categoria, prendas, bodega)
            else:
                print("\n La categoria no puede estar vacia.")

        #OPCION 2: BUSQUEDA POR RANGO DE PRECIO
        elif opcion == 2:
            datos_validos = False

            while datos_validos == False:
                try:
                    precio_minimo = int(input(" \n Ingrese el precio minimo: "))
                    precio_maximo = int(input("\n Ingrese el precio maximo: "))

                    if precio_minimo >= 0 and precio_maximo >=0 and precio_minimo <= precio_maximo:
                        datos_validos = True
                    else:
                        print("\n Error: el precio minimo y maxio deben ser mayores o iguales a 0.")
                except ValueError:
                    print("\n Error: debe ingresar numeros enteros.")

                busqueda_precio(precio_minimo, precio_maximo, prendas, bodega)

        #OPCION 3: ACTUALIZAR PRECIO
        elif opcion == 3: 
            seguir_actualizando = "si"

            while seguir_actualizando == "si":
                codigo = input("\n Ingrese codigo de la prenda: ")     
                precio_valido = False
                nuevo_precio = 0

                while precio_valido == False:
                    try:
                        nuevo_precio = int(input("\n Ingrese nuevo precio: "))
                        if validar_precio(nuevo_precio) == True:
                            precio_valido = True
                        else:
                            print("\n Error: el nuevo precio debe ser un entero mayo a 0.")
                    except ValueError:
                        print("\n Error: debe ingresar un valor entero.")

                        resultado = actualizar_precio(codigo, nuevo_precio, bodega)

                        if resultado == True:
                            print("\n Precio actualizado.")
                        else:
                            print("\n Error: el codigo no existe.")

                            respuesta_valida = False

                            while respuesta_valida == False:
                                seguir_actualizando = input("n ¿Desea actualizar otro precio (si/no)")  
                                                





                
