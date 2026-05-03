from flask import Flask, render_template, request, redirect

app = Flask(__name__)

contacts = []

@app.route('/')
def index():
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    phone = request.form['phone']
    contacts.append({'name': name, 'phone': phone})
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    contacts.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)