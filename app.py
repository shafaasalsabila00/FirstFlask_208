from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    nama = nim = kelas = None
    if request.method == 'POST':
        nama = request.form.get('nama')
        nim = request.form.get('nim')
        kelas = request.form.get('kelas')
    return render_template('index.html', nama=nama, nim=nim, kelas=kelas)

if __name__ == '__main__':
    app.run(debug=True)



