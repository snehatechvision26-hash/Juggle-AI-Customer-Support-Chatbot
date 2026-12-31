# Sample order database

orders = {
    "JUG101": {
        "customer": "Aarav",
        "product": "Wireless Headphones",
        "status": "Shipped",
        "delivery": "2 January 2027"
    },

    "JUG102": {
        "customer": "Priya",
        "product": "Classic Cotton T-Shirt",
        "status": "Processing",
        "delivery": "5 January 2027"
    },

    "JUG103": {
        "customer": "Rahul",
        "product": "Everyday Sneakers",
        "status": "Delivered",
        "delivery": "28 December 2026"
    }
}
# Function to search for an order

def get_order_status(order_id):

    order = orders.get(order_id.upper())

    if order:
        return order

    return None