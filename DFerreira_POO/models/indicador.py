import requests
import oracledb

from models.conexion_bd import ConexionBD

URL_BASE = "https://findic.cl/api"
INDICADORES_PERMITIDOS = ["dolar", "euro", "uf", "utm", "ipc"]

class Indicador:

    codigo: str
    nombre: str
    unidad_medida: str
    valor: float
    fecha: str

    def __str__(self):
        return f"{self.nombre} ({self.codigo}): {self.valor} {self.unidad_medida} | Fecha: {self.fecha}"

    def obtenerIndicadorAPI(self, codigo):
        print("Obteniendo informacion desde la API..... ")
        try:
            respuesta = requests.get(f"{URL_BASE}/{codigo}", timeout=10)
            respuesta.raise_for_status()  
            datos = respuesta.json() 
            
            ultimo = datos["serie"][0]    # el valor reciente
            self.codigo = datos["codigo"]
            self.nombre = datos["nombre"]
            self.unidad_medida = datos["unidad_medida"]
            self.valor = round(float(ultimo["valor"]), 2)
            self.fecha = ultimo["fecha"][:10]  
            return True

        except requests.exceptions.Timeout:
            print("Error: el servicio tardo demasiado en responder.")
        except requests.exceptions.HTTPError:
            print("Error: el servicio respondio con un error (indicador no encontrado o servicio caido).")
        except (ValueError, KeyError, IndexError):
            print("Error: el servicio entrego datos en un formato inesperado.")
        except requests.exceptions.RequestException:
            print("Error: no se pudo conectar. Revise su conexion a internet.")
        return False

    def insertar(self, usuario_consulta):
        c = ConexionBD()
        if c.conexion is None:
            return False
        try:
            sql = """INSERT INTO historial_indicadores
                     (codigo_indicador, nombre_indicador, unidad_medida, valor,
                      fecha_indicador, usuario_consulta)
                     VALUES (:codigo, :nombre, :unidad, :valor, :fecha, :usuario)"""
            c.cursor.execute(sql, codigo=self.codigo, nombre=self.nombre, unidad=self.unidad_medida,
                             valor=self.valor, fecha=self.fecha, usuario=usuario_consulta)
            c.conexion.commit()
            return True
        except oracledb.DatabaseError:
            c.conexion.rollback()
            print("Ha ocurrido un error al insertar en Oracle")
            return False
        finally:
            c.cerrar()
