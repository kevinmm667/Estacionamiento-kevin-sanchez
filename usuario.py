class usuario:
    def __init__(self, nombre, cedula, tipo_usuario):
        self.nombre = nombre
        self.cedula_usuario = cedula
        self.tipo_usuario = tipo_usuario

#Encapsulamiento get/set

    def set_nombre(self, nuevo_nombre):
        self.nombre = nuevo_nombre
    def get_nombre(self):
        return self.nombre
    
    def set_cedula(self, nueva_cedula):
        self.cedula_usuario = nueva_cedula
    def get_cedula(self):
        return self.cedula_usuario
    
    def set_tipo_usuario(self, nuevo_tipo_usuario):
        self.tipo_usuario = nuevo_tipo_usuario
    def get_tipo_usuario(self):
        return self.tipo_usuario
    
        

#mostrar informacion

    def mostrar_info(self):
        print(f"nombre: {self.nombre}")
        print(F"ID : {self.cedula_usuario}")
        print(f"tipo de usuario: {self.tipo_usuario}")
        