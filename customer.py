class Customer:
    def __init__(self, name):
        self.name = name
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("Customer name must be a string")
        if len(value) < 1 or len(value) > 15:
            raise Exception("Customer name must be between 1 and 15 characters")
        self._name = value
    
    def orders(self):
        # Import here to avoid circular imports
        from order import Order
        customer_orders = []
        for order in Order.all:
            if order.customer is self:
                customer_orders.append(order)
        return customer_orders
    
    def coffees(self):
        # Get all unique coffees this customer has ordered
        my_orders = self.orders()
        unique_coffees = []
        for order in my_orders:
            if order.coffee not in unique_coffees:
                unique_coffees.append(order.coffee)
        return unique_coffees
    
    def create_order(self, coffee, price):
        from order import Order
        new_order = Order(self, coffee, price)
        return new_order
    
    @classmethod
    def most_aficionado(cls, coffee):
        from order import Order
        # Dictionary to track how much each customer spent on this coffee
        spending_by_customer = {}
        
        # Go through all orders and sum up spending per customer for this coffee
        for order in Order.all:
            if order.coffee is coffee:
                customer = order.customer
                if customer in spending_by_customer:
                    spending_by_customer[customer] += order.price
                else:
                    spending_by_customer[customer] = order.price
        
        # Return None if no one ordered this coffee
        if len(spending_by_customer) == 0:
            return None
        
        # Find the customer who spent the most
        highest_spender = None
        highest_amount = 0
        for customer, amount in spending_by_customer.items():
            if amount > highest_amount:
                highest_amount = amount
                highest_spender = customer
        
        return highest_spender