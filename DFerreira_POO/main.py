import getpass 
from models.usuario import Usuario
from models.indicador import Indicador, INDICADORES_PERMITIDOS


print("Programa EcoTech Solutions - Indicadores economicos (mindicador.cl)")
#---maximo 3 intentos para ingresar---
u = Usuario()
autenticado = False
for intento in range(3):
    u.username = input("USUARIO: ").strip()
    password = getpass.getpass("PASSWORD: ").strip() 

    if u.username == "" or password == "":
        print("El usuario y la contraseña no pueden estar vacios.\n")

#main-- luego de que se haga la autenticacion correcta.
    
    while True:
        print("\nIngresa una de las siguientes opciones")
        print("1. Consultar indicador")
        print("0. Salir")
        
        opcion = input().strip()
        if opcion == "1":
            print("Indicadores permitidos:", ", ".join(INDICADORES_PERMITIDOS))
            codigo = input("Indicador: ").strip().lower()
            if codigo not in INDICADORES_PERMITIDOS:
                print("Error: indicador no permitido.")
                continue
            i = Indicador()
            if i.obtenerIndicadorAPI(codigo):
                print(i)
                if i.insertar(u.username):
                    print("Consulta guardada correctamente")
        elif opcion == "0":
            break
        else:
            print("Opcion no valida")

print("FIN DEL PROGRAMA")