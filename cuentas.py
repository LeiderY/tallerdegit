# R1: Crear 3 tipos de cuentas con diferentes rangos, permisos y utilidades

class Cuenta:
    def __init__(self, usuario):
        self.usuario = usuario

    def permisos(self):
        return "Sin permisos asignados."


class Estudiante(Cuenta):
    def permisos(self):
        return "Acceso a cursos, materiales y notas."


class Profesor(Cuenta):
    def permisos(self):
        return "Acceso a cursos, subir materiales, calificar estudiantes."


class Administrador(Cuenta):
    def permisos(self):
        return "Acceso total al sistema, gestión de usuarios y reportes."


# Ejemplo de uso
cuentas = [
    Estudiante("Pedro"),
    Profesor("Ana"),
    Administrador("Carlos")
]

for cuenta in cuentas:
    print(f"Usuario: {cuenta.usuario} | Rango: {type(cuenta).__name__} | Permisos: {cuenta.permisos()}")

# R2: El usuario debe poder crear su cuenta según su rango

class Cuenta:
    def __init__(self, usuario, tipo):
        self.usuario = usuario
        self.tipo = tipo

    def mostrar_info(self):
        if self.tipo == "estudiante":
            return f"Cuenta de ESTUDIANTE creada para {self.usuario}. Permisos: Acceso a cursos y materiales."
        elif self.tipo == "profesor":
            return f"Cuenta de PROFESOR creada para {self.usuario}. Permisos: Subir materiales y calificar."
        elif self.tipo == "administrador":
            return f"Cuenta de ADMINISTRADOR creada para {self.usuario}. Permisos: Gestión total del sistema."
        else:
            return "Tipo de cuenta no válido."


# Simulación
nombre = "Pedro"
tipo = "estudiante"

cuenta_usuario = Cuenta(nombre, tipo)
print(cuenta_usuario.mostrar_info())
