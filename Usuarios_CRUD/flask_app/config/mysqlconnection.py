import pymysql.cursors
import os

class MySQLConnection:
    def __init__(self, base_datos):
        # Configuracion para conectar a la base de datos
        datos_conexion = {
            'host': os.environ.get('DB_HOST', 'localhost'),
            'user': os.environ.get('DB_USER', 'root'),
            'password': os.environ.get('DB_PASSWORD', ''),
            'db': base_datos,
            'charset': 'utf8mb4',
            'cursorclass': pymysql.cursors.DictCursor,
            'autocommit': True
        }
        self.connection = pymysql.connect(**datos_conexion)

    def query_db(self, consulta, datos=None):
        with self.connection.cursor() as cursor:
            try:
                # Ejecutar consulta con los datos
                consulta_formateada = cursor.mogrify(consulta, datos)
                print("Ejecutando consulta:", consulta_formateada)
                
                cursor.execute(consulta, datos)
                
                # Manejar diferentes tipos de consulta
                tipo_consulta = consulta.strip().lower()
                if tipo_consulta.startswith('insert'):
                    self.connection.commit()
                    return cursor.lastrowid
                elif tipo_consulta.startswith('select'):
                    resultado = cursor.fetchall()
                    return resultado
                else:
                    self.connection.commit()
                    return cursor.rowcount
            except Exception as error:
                print("Error en la base de datos:", error)
                return False

def connectToMySQL(base_datos):
    return MySQLConnection(base_datos)
