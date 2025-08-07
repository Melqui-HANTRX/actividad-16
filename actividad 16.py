class Libro:
    def __init__(self, titulo, autor, año_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.año_publicacion = año_publicacion

    def mostrar_info(self):
        print(f"Título: {self.titulo} - Autor: {self.autor} - Año de publicación: {self.año_publicacion}")


lista_libros = []


def agregar_libro():
    try:
        titulo = input("Ingresar título del libro: ")
        autor = input("Ingresar nombre del autor: ")
        año_publicacion = int(input("Ingresar año de publicación: "))
        libro = Libro(titulo, autor, año_publicacion)
        lista_libros.append(libro)
        print("Libro agregado.\n")
    except ValueError:
        print("Error: El año debe ser un número entero.\n")


def mostrar_libros():
    if not lista_libros:
        print("No hay libros registrados.\n")
    else:
        print("\nLista de libros:")
        i = 1
        for libro in lista_libros:
            print(f"{i}. ", end="")
            libro.mostrar_info()
            i += 1
        print()


def eliminar_libro():
    titulo_buscado = input("Ingresar el título del libro a eliminar: ")
    encontrado = False
    for libro in lista_libros:
        if libro.titulo.lower() == titulo_buscado.lower():
            lista_libros.remove(libro)
            print("Libro eliminado.\n")
            encontrado = True
            break
    if not encontrado:
        print("Libro no encontrado.\n")


while True:
    print("------ MENÚ ------")
    print("1. Agregar libro")
    print("2. Mostrar libros")
    print("3. Eliminar libro por título")
    print("4. Salir")

    try:
        opcion = int(input("Seleccionar una opción: "))
        match opcion:
            case 1:
                agregar_libro()
            case 2:
                mostrar_libros()
            case 3:
                eliminar_libro()
            case 4:
                print("Fin del programa.")
                break
            case _:
                print("Opción no válida.\n")
    except ValueError:
        print("Error: Debes ingresar un número entero.\n")

