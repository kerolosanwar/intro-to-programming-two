# ========== Q1: Strings longer than K ==========
def filter_strings(strings, k):
    return [s for s in strings if len(s) > k]


# ========== Q2: Area of circle or rectangle ==========
def area(shape, *dimensions):
    shape = shape.lower()
    if shape == "circle" and len(dimensions) == 1:
        radius = dimensions[0]
        return 3.14 * radius ** 2
    if shape == "rectangle" and len(dimensions) == 2:
        length, width = dimensions
        return length * width
    raise ValueError("Invalid shape or dimensions")


# ========== Q3 & Q4: Split email ==========
def split_email(email):
    email = email.strip()
    if email.count("@") != 1:
        return None
    username, domain = email.split("@")
    if not username or not domain:
        return None
    return username, domain


# ========== Q5: Sum numbers only ==========
def sum_numbers(items):
    total = 0
    for item in items:
        # bool is a subclass of int, so it must be excluded explicitly
        if isinstance(item, (int, float)) and not isinstance(item, bool):
            total += item
    return total


# ========== Q6: Restaurant ==========
class Restaurant:
    def __init__(self):
        self.menu_items = {}       # item name -> price
        self.book_table = {}       # table number -> customer name
        self.customer_orders = []  # list of dictionaries

    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price

    def book_tables(self, table_number, customer_name):
        if table_number in self.book_table:
            print(f"Table {table_number} is already booked.")
        else:
            self.book_table[table_number] = customer_name

    def customer_order(self, table_number, item, quantity=1):
        if item not in self.menu_items:
            print(f"{item} is not on the menu.")
        else:
            self.customer_orders.append(
                {"table": table_number, "item": item, "quantity": quantity}
            )

    def print_menu(self):
        print("\n--- Menu ---")
        for item, price in self.menu_items.items():
            print(f"{item}: {price}")

    def print_reservations(self):
        print("\n--- Table Reservations ---")
        for table, name in self.book_table.items():
            print(f"Table {table}: {name}")

    def print_orders(self):
        print("\n--- Customer Orders ---")
        for order in self.customer_orders:
            print(f"Table {order['table']}: {order['quantity']} x {order['item']}")


# ========== Q7: Bike Rental System ==========
class Customer:
    def __init__(self, name="", age=0):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_age(self):
        return self.__age

    def set_age(self, age):
        self.__age = age


class Bike:
    def __init__(self, name="", price=0):
        self.__name = name
        self.__price = price

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_price(self):
        return self.__price

    def set_price(self, price):
        self.__price = price


class MainBikeRental:
    def __init__(self):
        self.__bikes = []    # bikes available in the store
        self.__rentals = []  # bikes currently rented

    def get_bikes(self):
        return self.__bikes

    def set_bikes(self, bikes):
        self.__bikes = bikes

    def get_rentals(self):
        return self.__rentals

    def set_rentals(self, rentals):
        self.__rentals = rentals

    def addBike(self, bike):
        self.__bikes.append(bike)

    def requestBike(self, customer, number_of_bikes):
        if customer.get_age() <= 6:
            print(f"Sorry {customer.get_name()}, you must be older than 6.")
            return False
        if number_of_bikes <= 0:
            print("Number of bikes must be positive.")
            return False
        if number_of_bikes > len(self.__bikes):
            print("Please wait 10 mins.")
            return False
        for _ in range(number_of_bikes):
            self.__rentals.append(self.__bikes.pop())
        print(f"{customer.get_name()} rented {number_of_bikes} bike(s).")
        return True

    def returnBike(self, rentalTime, num_of_bikes):
        if rentalTime <= 0 or not 0 < num_of_bikes <= len(self.__rentals):
            print("Invalid return request.")
            return 0
        for _ in range(num_of_bikes):
            self.__bikes.append(self.__rentals.pop())
        bill = rentalTime * 40
        print(f"Returned {num_of_bikes} bike(s). Total bill: {bill}")
        return bill

    def totalCost(self):
        return sum(bike.get_price() for bike in self.__bikes)


# ========== Testing ==========
if __name__ == "__main__":
    print("--- Q1 ---")
    print(filter_strings(["apple", "pie", "banana"], 3))

    print("\n--- Q2 ---")
    print("Circle Area:", area("circle", 5))
    print("Rectangle Area:", area("rectangle", 4, 6))

    print("\n--- Q3 & Q4 ---")
    result = split_email(input("Enter your email: "))
    if result:
        print(f"Username: {result[0]}, Domain: {result[1]}")
    else:
        print("Invalid email address.")

    print("\n--- Q5 ---")
    print("Total Sum:", sum_numbers([10, "apple", 20, True, 5]))

    print("\n--- Q6 ---")
    restaurant = Restaurant()
    restaurant.add_item_to_menu("Pizza", 120)
    restaurant.add_item_to_menu("Burger", 90)
    restaurant.add_item_to_menu("Juice", 30)
    restaurant.book_tables(1, "Ahmed")
    restaurant.book_tables(2, "Sara")
    restaurant.customer_order(1, "Pizza", 2)
    restaurant.customer_order(2, "Burger")
    restaurant.customer_order(2, "Juice", 3)
    restaurant.print_menu()
    restaurant.print_reservations()
    restaurant.print_orders()

    print("\n--- Q7 ---")
    shop = MainBikeRental()
    shop.addBike(Bike("Mountain", 3000))
    shop.addBike(Bike("Road", 2500))
    shop.addBike(Bike("BMX", 2000))
    print("Total cost of bikes:", shop.totalCost())

    customer = Customer("Omar", 20)
    child = Customer("Ali", 5)
    shop.requestBike(customer, 2)
    shop.requestBike(child, 1)
    shop.requestBike(customer, 5)
    shop.returnBike(3, 2)
    print("Bikes in stock:", len(shop.get_bikes()))
