import os
import tempfile
import pandas as pd
from flask import Flask, render_template, request, send_file, jsonify
from app.temu import ProcesadorTEMU
from app.mail import ProcesadorMAIL

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        processor_type = request.form.get('processor', 'temu')
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Create processors
        if processor_type == 'temu':
            processor = ProcesadorTEMU()
        elif processor_type == 'mail':
            processor = ProcesadorMAIL()
        else:
            return jsonify({'error': 'Invalid processor type'}), 400
        
        # Create temporary files
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx') as input_file:
            file.save(input_file.name)
            input_path = input_file.name
            
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx') as output_file:
            output_path = output_file.name
        
        # Process file
        success, message = processor.procesar_archivo(input_path, output_path)
        
        if success:
            return send_file(
                output_path,
                as_attachment=True,
                download_name=f'processed_{file.filename}',
                mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
        else:
            return jsonify({'error': message}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        # Cleanup
        if 'input_path' in locals() and os.path.exists(input_path):
            os.unlink(input_path)
        if 'output_path' in locals() and os.path.exists(output_path):
            os.unlink(output_path)

if __name__ == '__main__':
    app.run(debug=True)