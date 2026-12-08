from curso import Curso
from tipos_curso import CursoEnVivo, CursoGrabado

Prog_101 = CursoGrabado("Programacion 101", "principiante")
Algoritmos = CursoGrabado("Algoritmos", "intermedio")

Samba = CursoEnVivo("Como bailar Samba","principiante")

Prog_101.inscribir("Andres")
Prog_101.inscribir("Camila")
print(Prog_101.inscribir("Camila")) # Estudiante ya esta en la lista
print(Prog_101.resumen()) # Titulo: Programacion 101, Nivel: principiante, Estudiantes: [Andres, Camila]

Samba.inscribir("Carlos1")
Samba.inscribir("Carlos2")
Samba.inscribir("Carlos3")
print(Samba.inscribir("Carlos4")) #Lo sentimos, no hay cupos disponibles :(

lista_cursos = [Prog_101, Algoritmos, Samba]

for curso in lista_cursos:
    print(curso.resumen())

lista_principiantes = []

for curso in lista_cursos:
    if curso.nivel == "principiante":
        lista_principiantes.append(curso.titulo)

print(lista_principiantes)