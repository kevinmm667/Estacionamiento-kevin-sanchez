contador = 0
class parqueadero:
    def __init__(self, puesto, fecha_entrada, hora_entrada, hora_salida, estado):
        self.puesto = puesto
        self.fecha_entrada = fecha_entrada
        self.hora_entrada = hora_entrada
        self.hora_salida = hora_salida
        self.estado = estado
        self.tabla=[]
        
    
#Encapsulamiento get/set
    def set_puesto(self, nuevo_puesto):
        self.puesto = nuevo_puesto
    def get_puesto(self):
        return self.puesto
    
    def set_fecha_entrada(self, nueva_fecha_entrada):
        self.fecha_entrada = nueva_fecha_entrada
    def get_fecha_entrada(self):
        return self.fecha_entrada
    
    def set_hora_entrada(self, nueva_hora_entrada):
        self.hora_entrada = nueva_hora_entrada
    def get_hora_entrada(self):
        return self.hora_entrada
    
    def set_hora_salida(self, nueva_hora_salida):
        self.hora_salida = nueva_hora_salida
    def get_hora_salida(self):
        return self.hora_salida
    
    def set_estado(self, nuevo_estado):
        self.estado = nuevo_estado
    def get_estado(self):
        return self.estado
    
        
        
# mostrar informacion

    def mostrar_info(self):
        print(F"puesto: {self.puesto}")
        print(f"fecha de entrada {self.fecha_entrada}")
        print(F"hora de entrada: {self.hora_entrada}")
        print(F"hora de salida: {self.hora_salida}")
        print(F"estado {self.estado}")

    def armar_texto(self, usuario, carro):
        info = {
        "nombre": usuario.get_nombre(),
        "cedula": usuario.get_cedula(),
        "tipo_usuario": usuario.get_tipo_usuario(),
        "placa": carro.get_placa_carro(),
        "marca": carro.get_tipo_carro(),
        "color": carro.get_color_carro(),
        "puesto": self.puesto,
        "estado": self.estado
        }
        return info
    
    def guardar_registro(self, info):
        self.tabla.append(info)
        
        
    def mostrar_registro(self):
        print(self.tabla)