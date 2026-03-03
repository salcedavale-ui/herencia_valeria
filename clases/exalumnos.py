from clases.alumnos import Alumno
from clases.profesores import Profesor

#estamos aplicando herencia multiple
class Exalumnos(Alumno,Profesor):
    
    def __init__(self):
        super().__init__()
        self.titulo = ""
        
    def leerDatosExalumno(self):
        self.titulo = input("titulo del exalumno: ")
        
    def mostrarDatosExalumno(self):
        print(self.titulo)
