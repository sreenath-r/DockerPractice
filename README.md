# E-Shop - Simple Python E-Commerce Web App

A lightweight, easy-to-understand e-commerce web application built with Flask. Perfect for learning web development or as a starting point for a shopping platform.

## Features

- 📦 **Product Catalog** - Browse available products with details
- 🛒 **Shopping Cart** - Add/remove products and manage quantities
- 💳 **Checkout System** - Complete purchase with billing information
- 💾 **Session-Based Storage** - Cart persists during user session
- 🎨 **Responsive Design** - Works on desktop and mobile devices
- ⚡ **Simple and Clean** - Minimal dependencies, easy to understand and modify

## Project Structure

```
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── app/
│   ├── templates/        # HTML templates
│   │   ├── base.html    # Base template with navigation
│   │   ├── index.html   # Product listing page
│   │   ├── cart.html    # Shopping cart page
│   │   └── checkout.html # Checkout page
│   └── static/          # Static files (CSS, JS)
│       ├── css/
│       │   └── style.css # Styling
│       └── js/
│           └── script.js # Client-side functionality
└── README.md            # This file
```

## Requirements

- Python 3.7+
- Flask 3.0.0
- Werkzeug 3.0.1

## Installation

1. **Clone or download the project**

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Make sure you're in the project directory**

2. **Run the Flask app**:
   ```bash
   python app.py
   ```

3. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

4. **Stop the server** with `Ctrl+C`

## How to Use

### Browsing Products
- Visit the home page to see all available products
- Each product shows name, description, category, and price

### Shopping Cart
- Click "Add to Cart" on any product
- Navigate to the Cart page to view your selections
- Adjust quantities or remove items as needed
- View your total price

### Checkout
- Click "Proceed to Checkout" from the cart
- Fill in your billing and payment information
- Click "Complete Purchase" to place your order
- See order confirmation with order ID

## API Endpoints

The application provides these REST API endpoints:

- `POST /api/add-to-cart` - Add product to cart
- `GET /api/get-cart` - Get current cart contents
- `POST /api/remove-from-cart` - Remove product from cart
- `POST /api/update-cart` - Update product quantity
- `POST /api/clear-cart` - Clear entire cart
- `POST /api/checkout` - Process checkout

## Sample Products

The app comes with 6 sample products:
1. **Laptop** - $999.99 (Electronics)
2. **Smartphone** - $599.99 (Electronics)
3. **Wireless Headphones** - $149.99 (Audio)
4. **USB-C Cable** - $19.99 (Accessories)
5. **Screen Protector** - $9.99 (Accessories)
6. **Phone Case** - $24.99 (Accessories)

## Customization

### Adding New Products
Edit the `PRODUCTS` list in `app.py`:
```python
PRODUCTS = [
    {'id': 1, 'name': 'Product Name', 'price': 99.99, 'description': 'Description', 'category': 'Category'},
    # Add more products...
]
```

### Changing Styling
Modify `app/static/css/style.css` to customize colors, fonts, and layout.

### Adding More Pages
1. Create a new HTML template in `app/templates/`
2. Extend `base.html` for consistent styling
3. Add a new route in `app.py`

## Features to Consider Adding

- User authentication and accounts
- Database integration (SQLite, PostgreSQL, etc.)
- Product images
- Search and filtering
- Product reviews and ratings
- Order history
- Payment gateway integration (Stripe, PayPal)
- Email notifications

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5001)  # Change 5001 to another port
```

### Templates Not Found
Make sure you're running the app from the project root directory where `app.py` is located.

### Cart Not Persisting
The cart is stored in the Flask session. Clear your browser cookies or restart the server to reset it.

## Security Notes

⚠️ **This is a demonstration app. For production use:**
- Change the `secret_key` in `app.py`
- Use HTTPS
- Validate and sanitize all user inputs
- Never store actual credit card data
- Use a real payment processor
- Add authentication
- Use a proper database

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, review the code comments in `app.py` and the HTML templates for implementation details.

---

**Happy shopping!** 🛍️
