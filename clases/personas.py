class Persona(object):
    
    def __init__(self):
        self.nombre= ""
        self.apellidos= ""
        
    def leerDatosPersona(self):
        self.nombre = input("nombre: ")
        self.apellidos = input("apellidos: ")
        
    def mostrarDatosPersonales(self):
        print(self.nombre,self.apellidos)