from flask import Flask

# Crear la aplicacion de Flask
app = Flask(__name__)

# Configurar clave secreta
app.secret_key = "mi_clave_secreta_2024"
