from flask import Flask, render_template, request, redirect, url_for, flash, session
import re

app = Flask(__name__)
app.secret_key = 'secret123'

companies = []



@app.route('/')
def index():
    if not session.get('user'):
        return redirect(url_for('login'))
    return render_template('index.html')



@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        login = request.form.get('login')
        password = request.form.get('password')

        if not login or login.strip() == "":
            flash("LOGIN CANNOT BE EMPTY")
            return redirect(url_for('register'))

        if len(password) < 6:
            flash("PASSWORD MUST BE 6 CHARACTERS OR MORE")
            return redirect(url_for('register'))

        if not re.search(r"[A-Za-z]", password):
            flash("PASSWORD MUST CONTAIN LETTERS")
            return redirect(url_for('register'))

        if not re.search(r"\d", password):
            flash("PASSWORD MUST CONTAIN NUMBERS")
            return redirect(url_for('register'))

        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            flash("PASSWORD MUST CONTAIN SPECIAL SYMBOLS")
            return redirect(url_for('register'))

        companies.append({
            "login": login,
            "password": password
        })

        session['user'] = login
        flash("REGISTRATION SUCCESSFUL!")
        return redirect(url_for('index'))

    return render_template('register.html')



@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        login = request.form.get('logingit checkout -b feature/auth-system')
        password = request.form.get('password')

        for company in companies:
            if company['login'] == login and company['password'] == password:
                session['user'] = login
                flash("YOU ARE NOW LOGGED IN!")
                return redirect(url_for('index'))

        flash("WRONG PASSWORD OR LOGIN")

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('user', None)
    flash("YOU LOGGED OUT!")
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)