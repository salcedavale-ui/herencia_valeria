from clases.alumnos import Alumno
from clases.profesores import Profesor
from clases.exalumnos import Exalumnos
def main():
    #crear el objeto de la clase
    #al = Alumno()
    #al.leerDatosPersona()
    #al.leerDatosAlumno()
    #al.mostrarDatosPersona()
    #al.mostrarDatosAlumno()
    ##
    #prof = Profesor()
    #prof.leerDatosProfesor()
    #prof.mostrarDatosProfesor()
    
    #herencia multiple
    exa= Exalumnos()
    #llamada a los metodos
    exa.leerDatosPersona()
    exa.leerDatosAlumno()
    exa.leerDatosProfesor()
    exa.leerDatosExalumno
    
    print("*********************")
    exa.mostrarDatosPersona()
    exa.mostrarDatosAlumno()
    exa.mostrarDatosProfesor()
    exa.mostrarDatosExalumno
    
if __name__ == "__main__":
    main()
    