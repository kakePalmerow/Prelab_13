class Curso:
    def __init__(self, titulo, nivel):
        self.titulo = titulo
        self.nivel = nivel
        self._inscritos = []

    def inscribir(self, nombre_estudiante):
        if nombre_estudiante == "":
            return "error: nombre no puede estar vacio"
        elif nombre_estudiante not in self._inscritos:
            self._inscritos.append(nombre_estudiante)
        else:
            return "Estudiante ya esta en la lista"

    def obtener_inscritos(self):
        return self._inscritos

    def resumen(self):
        return f"Titulo: {self.titulo}, Nivel: {self.nivel}, Estudiantes: {self.obtener_inscritos()}"

