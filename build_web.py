import os
import shutil
from flask_frozen import Freezer
from app import app

# Configurar la aplicación para construcción
app.config['FREEZER_DESTINATION'] = 'dist'
app.config['FREEZER_BASE_URL'] = 'https://tu-usuario.github.io/tu-repositorio/'

freezer = Freezer(app)

if __name__ == '__main__':
    # Limpiar directorio de destino
    if os.path.exists('dist'):
        shutil.rmtree('dist')
    
    # Congelar la aplicación (generar archivos estáticos)
    freezer.freeze()
    
    # Copiar archivos estáticos adicionales si es necesario
    if os.path.exists('static'):
        shutil.copytree('static', 'dist/static')