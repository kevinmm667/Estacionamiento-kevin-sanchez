from usuario import usuario
from carro import carro
from parqueadero import parqueadero


# hacer instancia del objeto
obj_usuario = usuario("Mia", "1098465376" ," cliente")
obj_carro = carro("LMO345", "renault", "rojo")
obj_parqueadero = parqueadero("F7", "20/02/2026", "6:32 am", " 11:00 pm", " libre..." )

obj_usuario2 = usuario("Emily", "10843746587", "cliente")
obj_carro2 = carro("HPO878", "chevrolet", "blanco")
obj_parqueadero2 = parqueadero("A2", "14/06/2026", "2:00 pm", " ---- ", "ocupado..." )

obj_usuario3 = usuario("Kevin", "1093297760", "administrador")
obj_carro3 = carro("TJO002", "Toyota", "gris")
obj_parqueadero3 = parqueadero("A1", "20/02/2026", "6:15 am", " 12:00 pm", "libre" )

#llamar metodos
info = obj_parqueadero.armar_texto(obj_usuario, obj_carro)
info2 = obj_parqueadero2.armar_texto(obj_usuario2, obj_carro2)
info3 = obj_parqueadero3.armar_texto(obj_usuario3, obj_carro3)

obj_parqueadero.guardar_registro(info)
obj_parqueadero.guardar_registro(info2)
obj_parqueadero.guardar_registro(info3)

obj_parqueadero.mostrar_registro()





