
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# بيانات الدورات التجريبية
courses = [
    {
        'id': 1,
        'title': 'البرمجة للمبتدئين',
        'description': 'تعلم أساسيات البرمجة باستخدام Python',
        'instructor': 'أ. أحمد محمد',
        'duration': '8 أسابيع',
        'price': '299 ريال'
    },
    {
        'id': 2,
        'title': 'تطوير المواقع',
        'description': 'تعلم HTML, CSS, JavaScript وإنشاء مواقع تفاعلية',
        'instructor': 'أ. فاطمة علي',
        'duration': '12 أسبوع',
        'price': '499 ريال'
    },
    {
        'id': 3,
        'title': 'الذكاء الاصطناعي',
        'description': 'مقدمة في تعلم الآلة والذكاء الاصطناعي',
        'instructor': 'د. محمد حسن',
        'duration': '16 أسبوع',
        'price': '699 ريال'
    }
]

# قائمة الطلاب المسجلين
students = []

@app.route('/')
def index():
    return render_template('index.html', courses=courses)

@app.route('/courses')
def courses_page():
    return render_template('courses.html', courses=courses)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        student = {
            'name': request.form['name'],
            'email': request.form['email'],
            'phone': request.form['phone'],
            'course_id': int(request.form['course_id'])
        }
        students.append(student)
        return redirect(url_for('success'))
    return render_template('register.html', courses=courses)

@app.route('/success')
def success():
    return render_template('success.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
