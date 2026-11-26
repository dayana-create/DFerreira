from models.usuario import Usuario
import getpass
#getpass:contraseña invisible.
print("---Ingrese el usuario y contraseña---")

username = input("Nuevo Usuario: ").strip() #pase limpia la escritura 
password = getpass.getpass("Password (de min 8 caracteres): ").strip()

if username == "" or len(password) < 8 or len(password) > 15:
    print("Datos inválidos: usuario vacío o contraseña de largo incorrecto.")
elif Usuario().crear(username, password):
    print("Usuario creado correctamente")