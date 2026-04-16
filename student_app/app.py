from flask import Flask, render_template, request, redirect
from models import db, Student
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()


@app.route('/')
def index():
    students = Student.query.all()
    return render_template('index.html', students=students)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form.get('name')
        department = request.form.get('department')
        email = request.form.get('email')

        new_student = Student(name=name, department=department, email=email)
        db.session.add(new_student)
        db.session.commit()

        return redirect('/')

    return render_template('add_student.html')

if __name__ == '__main__':
    app.run(debug=True)