from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# --- Estructura de datos en memoria ---
tareas = []
siguiente_id = 1

def agregar_tarea(texto):
    global siguiente_id
    tareas.append({'id': siguiente_id, 'texto': texto, 'hecho': False})
    siguiente_id += 1

def completar_tarea(id_tarea):
    for tarea in tareas:
        if tarea['id'] == id_tarea:
            tarea['hecho'] = True
            break

# --- Rutas de la aplicación ---

@app.route('/')
def index():
    # Ordenar tareas: las pendientes (hecho=False) aparecen primero
    tareas_ordenadas = sorted(tareas, key=lambda t: t['hecho'])
    return render_template('index.html', tareas=tareas_ordenadas)

@app.route('/agregar', methods=['POST'])
def agregar():
    texto_tarea = request.form.get('texto_tarea')
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect(url_for('index'))

@app.route('/completar/<int:id>')
def completar(id):
    completar_tarea(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    # El modo debug permite ver cambios sin reiniciar el servidor manualmente
    app.run(debug=True)