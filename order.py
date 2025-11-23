class Order:
    # Class variable to keep track of all orders
    all = []
    
    def __init__(self, customer, coffee, price):
        self.customer = customer
        self.coffee = coffee
        self.price = price
        # Add this order to the list of all orders
        Order.all.append(self)
    
    @property
    def customer(self):
        return self._customer
    
    @customer.setter
    def customer(self, value):
        from customer import Customer
        if not isinstance(value, Customer):
            raise Exception("Customer must be an instance of Customer class")
        self._customer = value
    
    @property
    def coffee(self):
        return self._coffee
    
    @coffee.setter
    def coffee(self, value):
        from coffee import Coffee
        if not isinstance(value, Coffee):
            raise Exception("Coffee must be an instance of Coffee class")
        self._coffee = value
    
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, value):
        # Check if price is a number
        if not isinstance(value, (int, float)):
            raise Exception("Price must be a number")
        # Check if price is in valid range
        if value < 1.0 or value > 10.0:
            raise Exception("Price must be between 1.0 and 10.0")
        self._price = float(value)