from flask_app import app
from flask_app.controllers.usuarios import usuarios_blueprint

# Registrar blueprint de usuarios
app.register_blueprint(usuarios_blueprint)

if __name__ == '__main__':
	app.run(debug=True)
