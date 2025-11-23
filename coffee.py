class Coffee:
    def __init__(self, name):
        self.name = name
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("Coffee name must be a string")
        if len(value) < 3:
            raise Exception("Coffee name must be at least 3 characters long")
        self._name = value
    
    def orders(self):
        from order import Order
        coffee_orders = []
        for order in Order.all:
            if order.coffee is self:
                coffee_orders.append(order)
        return coffee_orders
    
    def customers(self):
        # Get all unique customers who ordered this coffee
        my_orders = self.orders()
        unique_customers = []
        for order in my_orders:
            if order.customer not in unique_customers:
                unique_customers.append(order.customer)
        return unique_customers
    
    def num_orders(self):
        # Count how many times this coffee was ordered
        my_orders = self.orders()
        return len(my_orders)
    
    def average_price(self):
        my_orders = self.orders()
        if len(my_orders) == 0:
            return 0
        
        # Calculate total price and divide by number of orders
        total_price = 0
        for order in my_orders:
            total_price += order.price
        
        average = total_price / len(my_orders)
        return average