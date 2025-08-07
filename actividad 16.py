class libro:
    def __init__(self, titulo,autor, año_depublicacion):
        self.titulo = titulo
        self.autor = autor
        self.año_publicacion = año_depublicacion

    def mostrar_informacion(self):
        print(f"titulo: {self.titulo}- autor: {self.autor}- año_publicacion: {self.año_publicacion}")

lista_de_libros = []

def agregar_libros():
    titulo = input("Titulo del libro: ")
    autor = input("Nombre del autor: ")
    año_publicacion = int(input("Ingrese el año de publicacion: "))
    lista_de_libros.append(libro)
    print("Libro agregado\n")
def mostrar_libro():
    if not lista_de_libros:
        print("No hay estudiantes agregados.")
    else:
        print("\nlista de estudiantes: ")
        i = 1




