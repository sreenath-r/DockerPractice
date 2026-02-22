// Update cart badge on page load
document.addEventListener('DOMContentLoaded', function() {
    updateCartBadge();
});

// Update cart badge count
function updateCartBadge() {
    fetch('/api/get-cart')
        .then(response => response.json())
        .then(data => {
            const badge = document.getElementById('cartBadge');
            if (badge) {
                badge.textContent = data.count;
            }
        });
}

// Add to cart functionality
const addToCartButtons = document.querySelectorAll('.add-to-cart-btn');
addToCartButtons.forEach(button => {
    button.addEventListener('click', function() {
        const productId = parseInt(this.getAttribute('data-product-id'));
        const productName = this.getAttribute('data-product-name');
        
        fetch('/api/add-to-cart', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                product_id: productId,
                quantity: 1
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // Show success message
                const originalText = this.textContent;
                this.textContent = '✓ Added!';
                this.style.backgroundColor = '#28a745';
                
                setTimeout(() => {
                    this.textContent = originalText;
                    this.style.backgroundColor = '';
                }, 1500);
                
                // Update cart badge
                updateCartBadge();
            }
        })
        .catch(error => console.error('Error:', error));
    });
});
