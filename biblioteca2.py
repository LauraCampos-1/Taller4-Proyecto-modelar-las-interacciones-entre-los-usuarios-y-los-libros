# SISTEMA DE GESTIÓN DE BIBLIOTECA
# Estructuras de Datos No Lineales: Árbol Binario de Búsqueda (BST)

# NODO DEL ÁRBOL

class Nodo:
    def __init__(self, dato):
        self.dato = dato        # Diccionario con los datos (libro o usuario)
        self.izquierdo = None   # Subárbol izquierdo (ID menor)
        self.derecho = None     # Subárbol derecho (ID mayor)

# ÁRBOL BINARIO DE BÚSQUEDA (BST)

class ArbolBST:
    def __init__(self):
        self.raiz = None

    #Inserción
    def insertar(self, dato):
        nuevo = Nodo(dato)
        if self.raiz is None:
            self.raiz = nuevo
            return True
        return self._insertar_recursivo(self.raiz, nuevo)

    def _insertar_recursivo(self, actual, nuevo):
        if nuevo.dato["id"] == actual.dato["id"]:
            return False  # ID duplicado
        elif nuevo.dato["id"] < actual.dato["id"]:
            if actual.izquierdo is None:
                actual.izquierdo = nuevo
                return True
            return self._insertar_recursivo(actual.izquierdo, nuevo)
        else:
            if actual.derecho is None:
                actual.derecho = nuevo
                return True
            return self._insertar_recursivo(actual.derecho, nuevo)

    #Búsqueda
    def buscar(self, id_buscado):
        return self._buscar_recursivo(self.raiz, id_buscado)

    def _buscar_recursivo(self, actual, id_buscado):
        if actual is None:
            return None
        if id_buscado == actual.dato["id"]:
            return actual.dato
        elif id_buscado < actual.dato["id"]:
            return self._buscar_recursivo(actual.izquierdo, id_buscado)
        else:
            return self._buscar_recursivo(actual.derecho, id_buscado)

    #Eliminación
    def eliminar(self, id_eliminar):
        self.raiz, eliminado = self._eliminar_recursivo(self.raiz, id_eliminar)
        return eliminado

    def _eliminar_recursivo(self, actual, id_eliminar):
        if actual is None:
            return actual, False
        if id_eliminar < actual.dato["id"]:
            actual.izquierdo, eliminado = self._eliminar_recursivo(actual.izquierdo, id_eliminar)
        elif id_eliminar > actual.dato["id"]:
            actual.derecho, eliminado = self._eliminar_recursivo(actual.derecho, id_eliminar)
        else:
            # Nodo encontrado — tres casos
            if actual.izquierdo is None:
                return actual.derecho, True
            elif actual.derecho is None:
                return actual.izquierdo, True
            # Caso con dos hijos: reemplazar con el sucesor (mínimo del subárbol derecho)
            sucesor = self._minimo(actual.derecho)
            actual.dato = sucesor.dato
            actual.derecho, eliminado = self._eliminar_recursivo(actual.derecho, sucesor.dato["id"])
            return actual, True
        return actual, eliminado

    def _minimo(self, nodo):
        while nodo.izquierdo is not None:
            nodo = nodo.izquierdo
        return nodo

    # Recorrido en orden (inorden) 
    def inorden(self):
        elementos = []
        self._inorden_recursivo(self.raiz, elementos)
        return elementos

    def _inorden_recursivo(self, actual, elementos):
        if actual is not None:
            self._inorden_recursivo(actual.izquierdo, elementos)
            elementos.append(actual.dato)
            self._inorden_recursivo(actual.derecho, elementos)

    def esta_vacio(self):
        return self.raiz is None

# ÁRBOLES PRINCIPALES DEL SISTEMA

arbol_libros   = ArbolBST()
arbol_usuarios = ArbolBST()

# OPERACIONES DEL SISTEMA

def agregar_libro():
    print("\n─ Agregar Nuevo Libro ─")
    id_libro = input("Ingrese el ID del libro: ").strip()

    if not id_libro:
        print("[ERROR] El ID no puede estar vacío.")
        return

    if arbol_libros.buscar(id_libro):
        print(f"\n[ERROR] El ID '{id_libro}' ya existe. Intente con otro.")
        return

    titulo = input("Ingrese el título del libro: ").strip()
    if not titulo:
        print("[ERROR] El título no puede estar vacío.")
        return

    autor     = input("Ingrese el autor del libro: ").strip()
    editorial = input("Ingrese la editorial del libro: ").strip()
    genero    = input("Ingrese el género del libro: ").strip()

    nuevo_libro = {
        "id":         id_libro,
        "titulo":     titulo,
        "autor":      autor,
        "editorial":  editorial,
        "genero":     genero,
        "disponible": True
    }

    arbol_libros.insertar(nuevo_libro)
    print(f"\nLibro '{titulo}' agregado exitosamente.\n")


def agregar_usuario():
    print("\n─ Agregar Nuevo Usuario ─")
    id_usuario = input("Ingrese el ID del usuario: ").strip()

    if not id_usuario:
        print("[ERROR] El ID de usuario no puede estar vacío.")
        return

    if arbol_usuarios.buscar(id_usuario):
        print(f"\n[ERROR] El ID de usuario '{id_usuario}' ya existe.\n")
        return

    nombre = input("Ingrese el nombre del usuario: ").strip()
    if not nombre:
        print("[ERROR] El nombre no puede estar vacío.")
        return

    nuevo_usuario = {
        "id":        id_usuario,
        "nombre":    nombre,
        "prestamos": []
    }

    arbol_usuarios.insertar(nuevo_usuario)
    print(f"\nUsuario '{nombre}' agregado exitosamente.\n")


def prestar_libro():
    print("\n─ Prestar Libro ─")
    uid = input("ID del usuario que desea tomar prestado el libro: ").strip()
    bid = input("ID del libro que desea tomar prestado: ").strip()

    user = arbol_usuarios.buscar(uid)
    book = arbol_libros.buscar(bid)

    if not user:
        print("Usuario no encontrado.")
        return
    if not book:
        print("Libro no encontrado.")
        return
    if not book["disponible"]:
        print("El libro ya está prestado.")
        return
    if len(user["prestamos"]) >= 3:
        print(f"[ERROR] {user['nombre']} ya tiene el máximo de 3 libros permitidos.")
        return

    book["disponible"] = False
    user["prestamos"].append(bid)
    print(f"\nPréstamo exitoso: {book['titulo']} ─► {user['nombre']}\n")


def devolver_libro():
    print("\n─ Devolver Libro ─")
    bid = input("Ingrese el ID del libro a devolver: ").strip()
    print()

    book = arbol_libros.buscar(bid)

    if not book:
        print("Libro no encontrado.")
        return
    if book["disponible"]:
        print("El libro ya estaba en la biblioteca (no estaba prestado).")
        return

    #Buscar el usuario que tiene el libro
    dueño = None
    for u in arbol_usuarios.inorden():
        if bid in u["prestamos"]:
            dueño = u
            break

    book["disponible"] = True
    if dueño:
        dueño["prestamos"].remove(bid)
        print(f"Libro '{book['titulo']}' devuelto por {dueño['nombre']}.")
    else:
        print(f"Libro '{book['titulo']}' devuelto (no se encontró quién lo tenía).")
    print()


def mostrar_libros():
    print("\n─ Inventario de Libros ─")
    if arbol_libros.esta_vacio():
        print("La biblioteca está vacía.")
    else:
        for l in arbol_libros.inorden():
            estado = "Disponible" if l["disponible"] else "Prestado"
            print(f"ID: {l['id']} | Título: {l['titulo']} | Autor: {l['autor']} | "
                  f"Editorial: {l['editorial']} | Género: {l['genero']} | Estado: {estado}")
    print()


def mostrar_usuarios():
    print("\n─ Usuarios Registrados ─")
    if arbol_usuarios.esta_vacio():
        print("No hay usuarios registrados.")
    else:
        for u in arbol_usuarios.inorden():
            print(f"ID: {u['id']} | Nombre: {u['nombre']} | Préstamos: {u['prestamos']}")
    print()


def eliminar_libro():
    print("\n─ Eliminar Libro ─")
    bid = input("Ingrese el ID del libro a eliminar: ").strip()

    book = arbol_libros.buscar(bid)
    if not book:
        print("Libro no encontrado.")
        return
    if not book["disponible"]:
        print("[ERROR] No se puede eliminar un libro que está prestado.")
        return

    arbol_libros.eliminar(bid)
    print(f"Libro '{book['titulo']}' eliminado del sistema.\n")


def eliminar_usuario():
    print("\n─ Eliminar Usuario ─")
    uid = input("Ingrese el ID del usuario a eliminar: ").strip()

    user = arbol_usuarios.buscar(uid)
    if not user:
        print("Usuario no encontrado.")
        return
    if user["prestamos"]:
        print("[ERROR] No se puede eliminar un usuario con préstamos activos.")
        return

    arbol_usuarios.eliminar(uid)
    print(f"Usuario '{user['nombre']}' eliminado del sistema.\n")

# MENÚ PRINCIPAL

while True:
    print("=" * 40)
    print("      SISTEMA DE GESTIÓN DE BIBLIOTECA")
    print("      Árbol Binario de Búsqueda (BST)")
    print("=" * 40)
    print("1. Agregar libro")
    print("2. Agregar usuario")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Mostrar libros")
    print("6. Mostrar usuarios")
    print("7. Eliminar libro")
    print("8. Eliminar usuario")
    print("9. Salir")

    opcion_input = input("\nSeleccione una opción: ")

    if not opcion_input.isdigit():
        print("Error: Por favor, ingrese un número del 1 al 9.")
        continue

    opcion = int(opcion_input)

    if   opcion == 1: agregar_libro()
    elif opcion == 2: agregar_usuario()
    elif opcion == 3: prestar_libro()
    elif opcion == 4: devolver_libro()
    elif opcion == 5: mostrar_libros()
    elif opcion == 6: mostrar_usuarios()
    elif opcion == 7: eliminar_libro()
    elif opcion == 8: eliminar_usuario()
    elif opcion == 9:
        print("Gracias por visitarnos, hasta luego.")
        break
    else:
        print("Opción no válida, por favor intente de nuevo.")