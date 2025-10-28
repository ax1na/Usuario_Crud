from flask import render_template, request, redirect, Blueprint
from flask_app.models.usuario import Usuario

# Definir el blueprint
usuarios_blueprint = Blueprint('usuarios', __name__, url_prefix='/')

# Pagina principal - mostrar todos los usuarios
@usuarios_blueprint.route('/')
def index():
    lista_usuarios = Usuario.obtener_todos()
    return render_template("index.html", all_users=lista_usuarios)

# Formulario para crear nuevo usuario
@usuarios_blueprint.route('/new')
def new_user_form():
    return render_template("new.html")

# Procesar creacion de nuevo usuario
@usuarios_blueprint.route('/create', methods=['POST'])
def create_user():
    datos_formulario = {
        'first_name': request.form['first_name'],
        'last_name': request.form['last_name'],
        'email': request.form['email']
    }
    Usuario.crear_usuario(datos_formulario)
    return redirect('/')

# Mostrar detalles de un usuario individual
@usuarios_blueprint.route('/show/<int:user_id>')
def show_user(user_id):
    usuario_seleccionado = Usuario.obtener_por_id(user_id)
    return render_template("show.html", user=usuario_seleccionado)

# Formulario para editar usuario existente
@usuarios_blueprint.route('/edit/<int:user_id>')
def edit_user(user_id):
    usuario_a_editar = Usuario.obtener_por_id(user_id)
    return render_template("edit.html", user=usuario_a_editar)

# Procesar actualizacion de usuario
@usuarios_blueprint.route('/update/<int:user_id>', methods=['POST'])
def update_user(user_id):
    datos_actualizacion = {
        'id': user_id,
        'first_name': request.form['first_name'],
        'last_name': request.form['last_name'],
        'email': request.form['email']
    }
    Usuario.actualizar_usuario(datos_actualizacion)
    return redirect('/show/' + str(user_id))

# Eliminar usuario
@usuarios_blueprint.route('/delete/<int:user_id>')
def delete_user(user_id):
    Usuario.eliminar_por_id(user_id)
    return redirect('/')
