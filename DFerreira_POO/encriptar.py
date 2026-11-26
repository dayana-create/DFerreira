from models.usuario import Usuario
# instala previamente con: pip install bcrypt
import bcrypt

usuario = Usuario()
usuario.username = input("Ingresa nombre del usuario a registrar: ")
# Aquí se guarda la contraseña tal cual vendrá escrita por el usuario (sin encriptar)
password = input("Ingresa la contraseña: ")

password_codificado = password.encode("utf-8")
password_encriptado = bcrypt.hashpw(password_codificado, bcrypt.gensalt())

usuario.password_hash = password_encriptado.decode("utf-8")
usuario.insertar()