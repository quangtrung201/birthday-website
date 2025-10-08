from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def serve_index():
    return render_template('index.html')

@app.route('/main')
def serve_main():
    return render_template('main.html')

@app.route('/anh')
def serve_anh():
    return render_template('anh.html')

@app.route('/loichuc')
def serve_loichuc():
    return render_template('loichuc.html')

@app.route('/love')
def serve_love():
    return render_template('love.html')

@app.route('/favicon.ico')
def serve_favicon():
    return send_from_directory(os.path.join(app.root_path, 'static'), 'favicon.ico')

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory(os.path.join(app.root_path, 'static'), filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))