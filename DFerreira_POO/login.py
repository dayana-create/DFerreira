from models.usuario import Usuario

print("---Ingrese el usuario y contraseña---")
u = Usuario()
u.username = input("USUARIO: ")
password = input("PASSWORD: ")

password_utf8 = password.encode('utf-8')

if u.login(password_utf8):
    # Aquí va a entrar si el checkpw da True, o sea que sí coinciden las contraseñas
    print("Login exitoso")
else:
    print("---Contraseña incorrecta---")