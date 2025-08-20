import time
import random
import requests
from mimesis import Generic
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv('.env')

# Configuration
API_URL = os.environ.get("FAST_API_ENDPOINT")
INTERVAL_SECONDS = 5  # Delay between sending orders

# Initialize Mimesis
generic = Generic('en')

# Possible order statuses
ORDER_STATUSES = ['pending', 'shipped', 'delivered', 'cancelled']

def generate_order():
    """Generate a fake order record."""
    order = {
        'order_id': generic.code.uuid(),
        'user_id': generic.person.identifier(),
        'amount': round(random.uniform(10.0, 500.0), 2),
        'timestamp': datetime.now().isoformat() + 'Z',
        'status': random.choice(ORDER_STATUSES)
    }
    return order

def send_order(order):
    """Send the order data to the API."""
    try:
        response = requests.post(API_URL, json=order)
        print(f"Sent order {order['order_id']} - Status Code: {response.status_code}")
    except requests.RequestException as e:
        print(f"Failed to send order: {e}")

def main():
    while True:
        order = generate_order()
        send_order(order)
        time.sleep(INTERVAL_SECONDS)

if __name__ == '__main__':
    main()
