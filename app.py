from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "smart_key_123" 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///smart_tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- Database Tables ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    expenses = db.relationship('Expense', backref='owner', lazy=True)

class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    amount = db.Column(db.Float)
    category = db.Column(db.String(50))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

with app.app_context():
    db.create_all()

# --- Routes ---
@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_expenses = Expense.query.filter_by(user_id=session['user_id']).all()
    total = sum(e.amount for e in user_expenses)
    
    # FIXED BUDGET AT 30,000
    budget_limit = 30000
    percent = min((total / budget_limit) * 100, 100)
    
    return render_template('index.html', expenses=user_expenses, total=total, percent=round(percent, 1))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        user_exists = User.query.filter_by(username=request.form['username']).first()
        if user_exists:
            flash("Username already taken!")
            return redirect(url_for('register'))
        
        hashed_pw = generate_password_hash(request.form['password'], method='pbkdf2:sha256')
        new_user = User(username=request.form['username'], password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('auth.html', mode='register')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and check_password_hash(user.password, request.form['password']):
            session['user_id'] = user.id
            return redirect(url_for('index'))
        flash("Invalid credentials")
    return render_template('auth.html', mode='login')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login'))

@app.route('/add', methods=['POST'])
def add():
    if 'user_id' in session:
        try:
            new_expense = Expense(
                title=request.form.get('title'),
                amount=float(request.form.get('amount')),
                category=request.form.get('category'),
                user_id=session['user_id']
            )
            db.session.add(new_expense)
            db.session.commit()
        except ValueError:
            flash("Please enter a valid number for the amount")
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    expense = Expense.query.get_or_404(id)
    if expense.user_id == session.get('user_id'):
        db.session.delete(expense)
        db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Using Port 5005 to avoid Mac AirPlay conflicts
    app.run(debug=True, port=5005)