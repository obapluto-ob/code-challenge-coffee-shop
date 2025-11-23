# Coffee Shop Domain Model

A Python application modeling a Coffee Shop domain with object-oriented programming principles.

## Overview

This project implements a domain model for a Coffee Shop with three main entities:
- **Customer**: Represents customers who place orders
- **Coffee**: Represents different coffee types available
- **Order**: Represents individual orders linking customers and coffees

## Relationships

- A Customer can place many Orders
- A Coffee can have many Orders  
- An Order belongs to one Customer and one Coffee
- Customer and Coffee have a many-to-many relationship through Order

## Setup

1. Create virtual environment:
```bash
pipenv install
pipenv shell
```

2. Install testing dependencies (optional):
```bash
pipenv install pytest
```

## Classes

### Customer (`customer.py`)
- **Attributes**: `name` (string, 1-15 characters)
- **Methods**:
  - `orders()`: Returns list of all orders for this customer
  - `coffees()`: Returns unique list of coffees ordered by this customer
  - `create_order(coffee, price)`: Creates new order for this customer
  - `most_aficionado(coffee)`: Class method returning customer who spent most on given coffee

### Coffee (`coffee.py`)
- **Attributes**: `name` (string, minimum 3 characters)
- **Methods**:
  - `orders()`: Returns list of all orders for this coffee
  - `customers()`: Returns unique list of customers who ordered this coffee
  - `num_orders()`: Returns total number of times this coffee was ordered
  - `average_price()`: Returns average price for this coffee

### Order (`order.py`)
- **Attributes**: 
  - `customer` (Customer instance)
  - `coffee` (Coffee instance)
  - `price` (float, 1.0-10.0)
- **Class Variable**: `all` - tracks all order instances

## Usage

Run the debug script to see the domain model in action:

```bash
python debug.py
```

## Validation

All classes include input validation:
- Customer names must be strings between 1-15 characters
- Coffee names must be strings with at least 3 characters
- Order prices must be numbers between 1.0-10.0
- Order customer/coffee must be proper class instances

## File Structure

```
coffee_shop/
├── customer.py      # Customer class implementation
├── coffee.py        # Coffee class implementation
├── order.py         # Order class implementation
├── debug.py         # Testing and demonstration script
└── README.md        # This file
```