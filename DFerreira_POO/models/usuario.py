import bcrypt
import oracledb

from models.conexion_bd import ConexionBD

class Usuario:
    id: int
    username: str
    password_hash: str  

    def login(self,password_utf8_ingresado: bytes):
        c = ConexionBD()
        if c.conexion is not None:
            try:
                # Bind variable (:uname): evita la inyeccion SQL
                sql = "SELECT id, username, password_hash FROM usuario WHERE username = :uname"
                c.cursor.execute(sql, uname=self.username)
                fila = c.cursor.fetchone()
                if fila:
                    return bcrypt.checkpw(password_utf8_ingresado, fila[2].encode('utf-8'))
                else:
                    return False

            except oracledb.DatabaseError:
                print("Ha ocurrido un error al consultar la base de datos")
                return False
            except ValueError:
                # Hash o contraseña con formato invalido: se trata como login fallido
                return False
            finally:
                if c.cursor: c.cursor.close()
                if c.conexion: c.conexion.close()
        else:
            print("No se puede hacer login sin conexion a la BD.")
            return 

    def insertar(self):
        c = ConexionBD()
        if c.conexion is not None:
            try:
                sql = "INSERT INTO usuario (username, password_hash) VALUES (:uname, :passh)"
                c.cursor.execute(sql, uname=self.username, passh=self.password_hash)
                c.conexion.commit()
                print("Usuario registrado exitosamente.")
                return True
            except oracledb.DatabaseError:
                c.conexion.rollback()
                print("No se pudo registrar el usuario (ya existe?).")
                return False
            finally:
                c.cerrar()
        else:
            print("No se puede insertar el usuario porque no hay conexion a la base de datos.")
            return False
