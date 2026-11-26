import oracledb

class ConexionBD:
    def __init__(self):
        self.conexion = None
        self.cursor = None
        user = "INACAP"
        password = "inacap"
        dsn = "localhost/xe"

        if not (user and password and dsn):
            print("Faltan las variables de entorno ORACLE_USER, ORACLE_PASSWORD y/o ORACLE_DSN.")
            return

        try:
            self.conexion = oracledb.connect(user=user, password=password, dsn=dsn)
            self.cursor = self.conexion.cursor()
        except oracledb.DatabaseError:
            print("No se pudo conectar a la base de datos. Revise la configuración.")
            self.conexion = None
            self.cursor = None

    def cerrar(self):
        if self.cursor is not None:
            self.cursor.close()
        if self.conexion is not None:
            self.conexion.close()
