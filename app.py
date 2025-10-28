from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://admin:password@my-rds-instance.c14uw6skyjgr.us-east-2.rds.amazonaws.com/my-rds-instance'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key'

db = SQLAlchemy(app)

# User Model
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(8), nullable=False)
    price = db.Column(db.Float)

    def __repr__(self):
        return f""

# Create tables
with app.app_context():
    db.create_all()

# Routes
@app.route('/')
def index():
    products = Product.query.all()
    return render_template('index.html', products=products)

@app.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        product_name = request.form['product_name']
        price = request.form['price']
        
        if not product_name or not price:
            flash('Product cannot be more than 5 letters. Price has to be a float.')
            return redirect(url_for('add_product'))
        
        try:
            new_product = Product(product_name=product_name, price=price)
            db.session.add(new_product)
            db.session.commit()
            return redirect(url_for('index'))
        except Exception as e:
            return redirect(url_for('add_product'))
    
    return render_template('add_product.html')
    
@app.route('/delete/<int:id>')
def delete_product(id):
    product = Product.query.get_or_404(id)
    try:
        db.session.delete(product)
        db.session.commit()
    except Exception as e:
        flash('The product could not be deleted')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)