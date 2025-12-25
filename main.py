import tkinter as tk
from tkinter import messagebox


# Классы для логики заказа (Builder, Decorator, Observer)

class PizzaOrder:
    def __init__(self):
        self.size = None
        self.crust = None
        self.toppings = []
        self.drinks = []

    def set_size(self, size):
        self.size = size
        return self

    def set_crust(self, crust):
        self.crust = crust
        return self

    def add_topping(self, topping):
        self.toppings.append(topping)
        return self

    def add_drink(self, drink):
        self.drinks.append(drink)
        return self

    def __str__(self):
        return f"Pizza: {self.size} crust, toppings: {', '.join(self.toppings)}, drinks: {', '.join(self.drinks)}"


class PizzaDecorator:
    def __init__(self, pizza_order):
        self._pizza_order = pizza_order

    def add_cheese(self):
        self._pizza_order.add_topping('extra cheese')
        return self

    def add_sauce(self):
        self._pizza_order.add_topping('extra sauce')
        return self

    def __str__(self):
        return str(self._pizza_order)


class Order:
    def __init__(self):
        self.status = "Order placed"
        self.observers = []

    def add_observer(self, observer):
        self.observers.append(observer)

    def remove_observer(self, observer):
        self.observers.remove(observer)

    def set_status(self, status):
        self.status = status
        self.notify_all()

    def notify_all(self):
        for observer in self.observers:
            observer.update(f"Your order is now: {self.status}")


class Customer:
    def update(self, message):
        print(f"Notification for customer: {message}")


# Графический интерфейс с использованием Tkinter
class PizzaOrderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pizza Order System")
        self.order = PizzaOrder()
        self.customer = Customer()
        self.order_status = Order()
        self.order_status.add_observer(self.customer)
        self.decorator = PizzaDecorator(self.order)

        # Инициализация интерфейса
        self.create_widgets()

    def create_widgets(self):
        # Размер пиццы
        self.size_label = tk.Label(self.root, text="Select Pizza Size:")
        self.size_label.pack()
        self.size_var = tk.StringVar(value="Medium")
        self.size_menu = tk.OptionMenu(self.root, self.size_var, "Small", "Medium", "Large")
        self.size_menu.pack()

        # Тип корки
        self.crust_label = tk.Label(self.root, text="Select Crust Type:")
        self.crust_label.pack()
        self.crust_var = tk.StringVar(value="Thin")
        self.crust_menu = tk.OptionMenu(self.root, self.crust_var, "Thin", "Stuffed", "Pan")
        self.crust_menu.pack()

        # Добавки
        self.topping_label = tk.Label(self.root, text="Select Toppings (comma separated):")
        self.topping_label.pack()
        self.toppings_entry = tk.Entry(self.root)
        self.toppings_entry.pack()

        # Напитки
        self.drinks_label = tk.Label(self.root, text="Select Drinks (comma separated):")
        self.drinks_label.pack()
        self.drinks_entry = tk.Entry(self.root)
        self.drinks_entry.pack()

        # Кнопка для завершения заказа
        self.complete_button = tk.Button(self.root, text="Complete Order", command=self.complete_order)
        self.complete_button.pack()

        # Статус заказа
        self.status_label = tk.Label(self.root, text="Order Status: Order placed")
        self.status_label.pack()

        # Кнопка для обновления статуса
        self.update_button = tk.Button(self.root, text="Update Order Status", command=self.update_status)
        self.update_button.pack()

    def complete_order(self):
        size = self.size_var.get()
        crust = self.crust_var.get()
        toppings = self.toppings_entry.get().split(",")
        drinks = self.drinks_entry.get().split(",")

        self.order.set_size(size).set_crust(crust)
        for topping in toppings:
            self.order.add_topping(topping.strip())
        for drink in drinks:
            self.order.add_drink(drink.strip())

        # Показываем итоговый заказ
        messagebox.showinfo("Order Completed", f"Your Order: {self.order}")
        self.status_label.config(text="Order Status: Pizza is being prepared")

    def update_status(self):
        new_status = self.order_status.status
        if new_status == "Order placed":
            self.order_status.set_status("Pizza is being prepared")
        elif new_status == "Pizza is being prepared":
            self.order_status.set_status("Pizza is ready for delivery")
        elif new_status == "Pizza is ready for delivery":
            self.order_status.set_status("Pizza is on its way")
        elif new_status == "Pizza is on its way":
            self.order_status.set_status("Pizza delivered")

        # Обновляем метку статуса
        self.status_label.config(text=f"Order Status: {self.order_status.status}")


# Создание графического интерфейса
if __name__ == "__main__":
    root = tk.Tk()
    app = PizzaOrderApp(root)
    root.mainloop()
