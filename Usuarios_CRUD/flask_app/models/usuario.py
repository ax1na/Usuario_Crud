from flask_app.config.mysqlconnection import connectToMySQL

class Usuario:
    # Nombre de la base de datos - cambiar por el nombre real
    nombre_bd = "usuarios_db"
    
    def __init__(self, datos_usuario):
        self.id = datos_usuario['id']
        self.first_name = datos_usuario['first_name']
        self.last_name = datos_usuario['last_name']
        self.email = datos_usuario['email']
        self.created_at = datos_usuario['created_at']
        self.updated_at = datos_usuario['updated_at']

    @classmethod
    def crear_usuario(cls, datos_usuario):  #las triple comillas son para escribir en multiples lineas
        consulta_sql = """ INSERT INTO users (first_name, last_name, email) 
            	    	VALUES (%(first_name)s, %(last_name)s, %(email)s);"""
        resultado = connectToMySQL(cls.nombre_bd).query_db(consulta_sql, datos_usuario)
        return resultado

    @classmethod
    def obtener_todos(cls):
        consulta_sql = "SELECT * FROM users ORDER BY id;"
        resultados = connectToMySQL(cls.nombre_bd).query_db(consulta_sql)
        lista_usuarios = []
        for fila_usuario in resultados:
            lista_usuarios.append(cls(fila_usuario))
        return lista_usuarios

    @classmethod
    def obtener_por_id(cls, id):
        consulta_sql = "SELECT * FROM users WHERE id = %(id)s;"
        datos_consulta = {'id': id}
        resultado = connectToMySQL(cls.nombre_bd).query_db(consulta_sql, datos_consulta)
        if resultado:
            return cls(resultado[0])
        return None
    
    @classmethod
    def actualizar_usuario(cls, datos_usuario):
        consulta_sql = """UPDATE users 
                    SET first_name=%(first_name)s, last_name=%(last_name)s, email=%(email)s 
                    WHERE id = %(id)s;"""
        resultado = connectToMySQL(cls.nombre_bd).query_db(consulta_sql, datos_usuario)
        return resultado
    
    @classmethod
    def eliminar_por_id(cls, id):
        consulta_sql = "DELETE FROM users WHERE id = %(id)s;"
        datos_consulta = {'id': id}
        resultado = connectToMySQL(cls.nombre_bd).query_db(consulta_sql, datos_consulta)
        return resultado
