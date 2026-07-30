import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from store.models import Customer, Order, OrderItem

FIRST_NAMES = [
    "Alice", "Bob", "Charlie", "David", "Emma", "Fiona", "George", "Hannah",
    "Ian", "Julia", "Kevin", "Laura", "Michael", "Nina", "Oliver", "Paula",
    "Quinn", "Rachel", "Sam", "Tina", "Ulysses", "Victoria", "Will", "Xena",
    "Yusuf", "Zoe"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
    "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez",
    "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"
]

CITIES = [
    "New York", "Los Angeles", "Chicago", "Houston", "Phoenix",
    "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose",
    "Austin", "Jacksonville", "Fort Worth", "Columbus", "Charlotte",
    "San Francisco", "Indianapolis", "Seattle", "Denver", "Washington"
]

PRODUCTS = [
    ("Wireless Mouse", 29.99),
    ("Mechanical Keyboard", 89.99),
    ("USB-C Hub", 39.99),
    ("4K Monitor", 349.99),
    ("Noise Canceling Headphones", 199.99),
    ("Laptop Stand", 45.00),
    ("HD Webcam", 69.99),
    ("Desk Mat", 25.00),
    ("External SSD 1TB", 119.99),
    ("Bluetooth Speaker", 59.99),
    ("Ergonomic Chair Pad", 34.50),
    ("Smartphone Stand", 15.99),
    ("USB Flash Drive 128GB", 19.99),
    ("Surge Protector", 24.99),
    ("Wireless Charger", 29.50)
]

STATUSES = ["completed", "pending", "shipped", "cancelled", "processing"]


class Command(BaseCommand):
    help = "Seed database with realistic initial data"

    def handle(self, *args, **options):
        self.stdout.write("Seeding data...")

        OrderItem.objects.all().delete()
        Order.objects.all().delete()
        Customer.objects.all().delete()

        random.seed(42)

        customers = []
        customer_names = set()
        while len(customers) < 50:
            name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
            if name not in customer_names:
                customer_names.add(name)
                city = random.choice(CITIES)
                customers.append(Customer(name=name, city=city))

        Customer.objects.bulk_create(customers)
        created_customers = list(Customer.objects.all())

        orders_to_create = []
        for i in range(1000):
            cust = random.choice(created_customers)
            status = random.choice(STATUSES)
            orders_to_create.append(Order(customer=cust, amount=Decimal('0.00'), status=status))

        Order.objects.bulk_create(orders_to_create)
        created_orders = list(Order.objects.all())

        items_to_create = []
        updated_orders = []

        for order in created_orders:
            order_total = Decimal('0.00')
            selected_products = random.sample(PRODUCTS, 5)
            for prod_name, price in selected_products:
                qty = random.randint(1, 4)
                unit_price = Decimal(str(price))
                item_total = unit_price * qty
                order_total += item_total
                items_to_create.append(
                    OrderItem(
                        order=order,
                        product_name=prod_name,
                        quantity=qty,
                        unit_price=unit_price
                    )
                )
            order.amount = order_total
            updated_orders.append(order)

        OrderItem.objects.bulk_create(items_to_create)
        Order.objects.bulk_update(updated_orders, ['amount'])

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded {len(created_customers)} customers, "
                f"{len(created_orders)} orders, and {len(items_to_create)} order items."
            )
        )
