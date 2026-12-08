from curso import Curso

class CursoGrabado(Curso):
    def __init__(self, titulo, nivel):
        super().__init__(titulo, nivel)
        self._inscritos = []

    def resumen(self):
        base = super().resumen()
        return f"{base}. El curso no tiene horario, se avanza a ritmo propio."

class CursoEnVivo(Curso):
    def __init__(self, titulo, nivel):
        super().__init__(titulo, nivel)
        self._inscritos = []
        self.horario = "11am a 12:30pm" 
        self.cupo_max = 3

    def inscribir(self, nombre_estudiante):
        if nombre_estudiante == "" :
            return "error: nombre no puede estar vacio"
        elif len(self._inscritos) == self.cupo_max:
            return "Lo sentimos, no hay cupos disponibles :("
        elif nombre_estudiante not in self._inscritos:
            self._inscritos.append(nombre_estudiante)
        else:
            return "Estudiante ya esta en la lista"
    def resumen(self):
        base = super().resumen()
        return f"{base}, Horario: {self.horario}"
