from models.usuario import Usuario
import bcrypt
import getpass

usuario = Usuario()
usuario.username = input("Ingresa nombre del usuario a registrar:").strip()
password = getpass.getpass("Ingresa la Password (de min 8 caracteres): ").strip()

# Validación de entradas
if usuario.username == "" or len(usuario.username) > 20:
    print("Usuario inválido: no puede estar vacío ni superar los 20 caracteres.")
elif len(password) < 8 or len(password) > 15:
    print("La contraseña debe tener entre 8 y 15 caracteres.")
else:
    # 1. encode(): convierte el texto en bytes, que es lo que necesita bcrypt
    password_codificado = password.encode("utf-8")
    # 2. hashpw(): genera el hash. gensalt() agrega una "sal" aleatoria, por eso la misma contraseña produce hashes distintos cada vez
    password_encriptado = bcrypt.hashpw(password_codificado, bcrypt.gensalt())
    # 3. decode(): vuelve a texto para poder guardarlo en la base de datos
    usuario.password_hash = password_encriptado.decode("utf-8")
    usuario.insertar()