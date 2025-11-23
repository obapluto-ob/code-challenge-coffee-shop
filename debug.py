# Testing my coffee shop classes
from customer import Customer
from coffee import Coffee
from order import Order

# Make some customers
obed = Customer("Obed")
nelson = Customer("Nelson")
reccardo = Customer("Reccardo")
dom = Customer("Dom")
adonis = Customer("Adonis")

# Make some coffees
americano = Coffee("Americano")
mocha = Coffee("Mocha")
flat_white = Coffee("Flat White")

# Create some orders
order1 = Order(obed, americano, 2.5)
order2 = Order(nelson, mocha, 4.0)
order3 = Order(reccardo, americano, 2.5)
order4 = Order(obed, mocha, 4.0)
order5 = Order(obed, americano, 2.5)
order6 = Order(dom, flat_white, 3.8)
order7 = Order(adonis, americano, 2.5)

print("Testing customer orders:")
print(f"Obed has {len(obed.orders())} orders")
print(f"Nelson has {len(nelson.orders())} orders")
print(f"Dom has {len(dom.orders())} orders")

print("\nTesting customer coffees:")
obed_coffees = obed.coffees()
print(f"Obed ordered: {[c.name for c in obed_coffees]}")

print("\nTesting coffee orders:")
print(f"Americano ordered {americano.num_orders()} times")
print(f"Americano average price: {americano.average_price()}")

print("\nTesting coffee customers:")
americano_customers = americano.customers()
print(f"Americano customers: {[c.name for c in americano_customers]}")

print("\nTesting most aficionado:")
top_customer = Customer.most_aficionado(americano)
print(f"Top Americano customer: {top_customer.name}")

print("\nTesting create order:")
new_order = nelson.create_order(flat_white, 3.5)
print(f"Nelson ordered {new_order.coffee.name} for {new_order.price}")

print("\nTesting validation:")
try:
    bad_customer = Customer("ThisNameIsTooLongForValidation")
except Exception as e:
    print(f"Error: {e}")

try:
    bad_coffee = Coffee("Hi")
except Exception as e:
    print(f"Error: {e}")

try:
    bad_order = Order(obed, americano, 20.0)
except Exception as e:
    print(f"Error: {e}")

print("\nDone testing!")