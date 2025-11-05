from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
import csv
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "secretkey123"

# Configure database (SQLite)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    mobile = db.Column(db.String(15))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))
    workshop = db.Column(db.String(100))
    branch = db.Column(db.String(100))

# Function to save data to CSV
def save_to_csv(user_data):
    csv_file = 'registrations.csv'
    file_exists = os.path.isfile(csv_file)
    
    with open(csv_file, 'a', newline='', encoding='utf-8') as file:
        fieldnames = ['id', 'name', 'mobile', 'email', 'workshop', 'branch', 'registration_date']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        
        # Write header if file doesn't exist
        if not file_exists:
            writer.writeheader()
        
        # Add registration date
        user_data['registration_date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        writer.writerow(user_data)

with app.app_context():
    db.drop_all()  # Drop existing tables to recreate with new schema
    db.create_all()

@app.route('/')
def home():
    return redirect(url_for('register'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        try:
            name = request.form['name']
            mobile = request.form['mobile']
            email = request.form['email']
            password = request.form['password']
            workshop = request.form['workshop']
            branch = request.form['branch']

            # Check if user exists
            if User.query.filter_by(email=email).first():
                flash("Email already registered! Please login.")
                return redirect(url_for('login'))

            # Save to database
            new_user = User(name=name, mobile=mobile, email=email, password=password, workshop=workshop, branch=branch)
            db.session.add(new_user)
            db.session.commit()
            
            # Save to CSV
            user_data = {
                'id': new_user.id,
                'name': name,
                'mobile': mobile,
                'email': email,
                'workshop': workshop,
                'branch': branch
            }
            save_to_csv(user_data)
            
            session['user'] = email
            flash("Registration successful!")
            return redirect(url_for('success'))
        except Exception as e:
            flash(f"Registration failed: {str(e)}")
            print(f"Registration error: {str(e)}")
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email, password=password).first()
        if user:
            session['user'] = email
            return redirect(url_for('success'))
        else:
            flash("Invalid credentials. Try again.")
    return render_template('login.html')


@app.route('/success')
def success():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('success.html')

if __name__ == "__main__":
    app.run(debug=True)
