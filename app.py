from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'  # Cambia por una clave segura

@app.route('/')
def index():
    return redirect(url_for('contacto'))

@app.route('/contacto', methods=['GET', 'POST'])
def contacto():
    if request.method == 'POST':
        # Obtener datos del formulario
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        mensaje = request.form.get('mensaje')
        
        # Validaciones básicas
        if not nombre or not email or not mensaje:
            flash('Todos los campos son obligatorios', 'error')
            return render_template('contacto.html')
        
        # Redirigir a la página de mostrar datos
        return render_template('mostrar_datos.html', 
                             nombre=nombre, 
                             email=email, 
                             mensaje=mensaje)
    
    return render_template('contacto.html')

if __name__ == '__main__':
    app.run(debug=True)