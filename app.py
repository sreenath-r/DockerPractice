from flask import Flask, render_template, request, jsonify, session
import json
from datetime import datetime

app = Flask(__name__, template_folder='app/templates', static_folder='app/static')
app.secret_key = 'your-secret-key-change-this'

# Sample product data
PRODUCTS = [
    {'id': 1, 'name': 'Laptop', 'price': 999.99, 'description': 'High-performance laptop', 'category': 'Electronics'},
    {'id': 2, 'name': 'Smartphone', 'price': 599.99, 'description': 'Latest smartphone model', 'category': 'Electronics'},
    {'id': 3, 'name': 'Wireless Headphones', 'price': 149.99, 'description': 'Premium sound quality', 'category': 'Audio'},
    {'id': 4, 'name': 'USB-C Cable', 'price': 19.99, 'description': 'Fast charging cable', 'category': 'Accessories'},
    {'id': 5, 'name': 'Screen Protector', 'price': 9.99, 'description': 'Tempered glass protector', 'category': 'Accessories'},
    {'id': 6, 'name': 'Phone Case', 'price': 24.99, 'description': 'Durable protective case', 'category': 'Accessories'},
]

@app.route('/')
def index():
    """Home page with product listing"""
    return render_template('index.html', products=PRODUCTS)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Product detail page"""
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if product:
        return render_template('product.html', product=product)
    return "Product not found", 404

@app.route('/cart')
def cart():
    """Shopping cart page"""
    return render_template('cart.html')

@app.route('/checkout')
def checkout():
    """Checkout page"""
    return render_template('checkout.html')

@app.route('/api/add-to-cart', methods=['POST'])
def add_to_cart():
    """API endpoint to add product to cart"""
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    if 'cart' not in session:
        session['cart'] = []
    
    # Check if product already in cart
    cart_item = next((item for item in session['cart'] if item['id'] == product_id), None)
    if cart_item:
        cart_item['quantity'] += quantity
    else:
        session['cart'].append({
            'id': product_id,
            'name': product['name'],
            'price': product['price'],
            'quantity': quantity
        })
    
    session.modified = True
    cart_count = sum(item['quantity'] for item in session['cart'])
    
    return jsonify({'success': True, 'message': 'Added to cart', 'cart_count': cart_count})

@app.route('/api/get-cart')
def get_cart():
    """API endpoint to get cart contents"""
    cart = session.get('cart', [])
    total = sum(item['price'] * item['quantity'] for item in cart)
    
    return jsonify({
        'cart': cart,
        'total': round(total, 2),
        'count': len(cart)
    })

@app.route('/api/remove-from-cart', methods=['POST'])
def remove_from_cart():
    """API endpoint to remove product from cart"""
    data = request.get_json()
    product_id = data.get('product_id')
    
    if 'cart' in session:
        session['cart'] = [item for item in session['cart'] if item['id'] != product_id]
        session.modified = True
    
    return jsonify({'success': True})

@app.route('/api/update-cart', methods=['POST'])
def update_cart():
    """API endpoint to update cart item quantity"""
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity')
    
    if 'cart' in session:
        item = next((item for item in session['cart'] if item['id'] == product_id), None)
        if item:
            if quantity <= 0:
                session['cart'] = [i for i in session['cart'] if i['id'] != product_id]
            else:
                item['quantity'] = quantity
            session.modified = True
    
    return jsonify({'success': True})

@app.route('/api/clear-cart', methods=['POST'])
def clear_cart():
    """API endpoint to clear entire cart"""
    session['cart'] = []
    session.modified = True
    return jsonify({'success': True})

@app.route('/api/checkout', methods=['POST'])
def process_checkout():
    """API endpoint to process checkout"""
    data = request.get_json()
    cart = session.get('cart', [])
    
    if not cart:
        return jsonify({'success': False, 'message': 'Cart is empty'}), 400
    
    # Validate required fields
    required_fields = ['name', 'email', 'address', 'city', 'zip_code', 'card_number']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'success': False, 'message': f'{field} is required'}), 400
    
    # Calculate total
    total = sum(item['price'] * item['quantity'] for item in cart)
    
    # Create order (in a real app, this would save to database)
    order = {
        'order_id': int(datetime.now().timestamp()),
        'customer': data.get('name'),
        'email': data.get('email'),
        'address': data.get('address'),
        'city': data.get('city'),
        'zip_code': data.get('zip_code'),
        'items': cart,
        'total': round(total, 2),
        'date': datetime.now().isoformat()
    }
    
    # Clear cart
    session['cart'] = []
    session.modified = True
    
    return jsonify({
        'success': True,
        'message': 'Order placed successfully!',
        'order': order
    })

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
