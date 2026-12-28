from abc import ABC, abstractmethod

class foodItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def display(self):
        print(self.name, ":- Rs.", self.price)

class order:
    def __init__(self):
        self.__items = [] #for private veriable we use __ 

    def add_item(self, food, quantity):
        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return

        self.__items.append((food, quantity))
        print(food.name, "added successfully!")

    def calculate_total(self):
        total = 0
        for food, quantity in self.__items:
            total += food.price * quantity
        return total

    def display_order(self):
        if not self.__items:
            print("Your order is empty.")
            return

        print("\n----- YOUR ORDER -----")
        for food, quantity in self.__items:
            print(food.name, "x", quantity, "= Rs.", food.price * quantity)

        print("Total Bill: Rs.", self.calculate_total())



class payment(ABC):
    @abstractmethod   #for abstract method declaration
    def pay(self, amount):
        pass

class UPIPayment(payment):  # 4. Payment Subclasses
    def pay(self, amount):
        print("Paid Rs.", amount, "using UPI successfully!")


class CardPayment(payment):
    def pay(self, amount):
        print("Paid Rs.", amount, "using Card successfully!")


class CashPayment(payment):
    def pay(self, amount):
        print("Paid Rs.", amount, "using Cash successfully!")

menu = [
    foodItem("Pizza", 150),
    foodItem("Burger", 80),
    foodItem("Sandwich", 60),
    foodItem("Pasta", 120)
]
def main():   # 6. Main Program
    my_order = order()

    while True:
        print("\nFOOD ORDERING SYSTEM")
        print("1. View Menu")
        print("2. Add Food to Order")
        print("3. View Order")
        print("4. Checkout and Pay")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nFOOD MENU")
            for i, food in enumerate(menu, start=1):
                print(i, end=". ")
                food.display()

        elif choice == "2":
            print("\nFOOD MENU")
            for i, food in enumerate(menu, start=1):
                print(i, end=". ")
                food.display()

            try:
                food_choice = int(input("Select food number: "))
                quantity = int(input("Enter quantity: "))

                if 1 <= food_choice <= len(menu):
                   my_order.add_item(menu[food_choice - 1], quantity)
                else:
                    print("Invalid food number.")

            except ValueError:
                print("Please enter valid numbers.")

        elif choice == "3":
            my_order.display_order()

        elif choice == "4":
            total = my_order.calculate_total()

            if total == 0:
                print("Please add food to your order first.")
                continue

            my_order.display_order()

            print("\nSelect Payment Method")
            print("1. UPI")
            print("2. Card")
            print("3. Cash")

            payment_choice = input("Enter payment choice: ")

            if payment_choice == "1":
                payment_method = UPIPayment()
            elif payment_choice == "2":
                payment_method= CardPayment()
            elif payment_choice == "3":
                payment_method= CashPayment()
            else:
                print("Invalid payment choice.")
                continue

            payment_method.pay(total)
            print("Thank you for ordering!")

            break

        elif choice == "5":
            print("Thank you! Visit again.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
