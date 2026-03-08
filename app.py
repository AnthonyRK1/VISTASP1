from flask import Flask, render_template
import os

app = Flask(__name__)

# ==========================
# RUTAS (solo vistas estáticas)
# ==========================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/pacientes')
def pacientes_list():
    return render_template('pacientes/list.html')

@app.route('/pacientes/add')
def add_paciente():
    return render_template('pacientes/form.html')

@app.route('/pacientes/edit')
def edit_paciente():
    return render_template('pacientes/form.html')

@app.route('/pacientes/detail')
def paciente_detail():
    return render_template('pacientes/detail.html')

@app.route('/expedientes/detail')
def expediente_detail():
    return render_template('expedientes/detail.html')

@app.route('/expedientes/edit')
def edit_expediente():
    return render_template('expedientes/form.html')

@app.route('/agenda')
def agenda_list():
    return render_template('agenda/list.html')

@app.route('/agenda/add')
def add_cita():
    return render_template('agenda/form.html')

@app.route('/agenda/edit')
def edit_cita():
    return render_template('agenda/form.html')

@app.route('/pagos')
def pagos_list():
    return render_template('pagos/list.html')

@app.route('/pagos/add')
def add_pago():
    return render_template('pagos/form.html')

@app.route('/catalogo')
def catalogo_list():
    return render_template('catalogo/list.html')

@app.route('/catalogo/add')
def add_servicio():
    return render_template('catalogo/form.html')

@app.route('/catalogo/edit')
def edit_servicio():
    return render_template('catalogo/form.html')

@app.route('/login')
def login():
    return render_template('auth/login.html')

@app.route('/register')
def register():
    return render_template('auth/register.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)