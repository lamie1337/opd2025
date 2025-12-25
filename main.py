import tkinter as tk
from tkinter import messagebox, ttk
import time
import random


class PizzaOrder:
    def __init__(self):
        self.size = "Средняя"
        self.crust = "Тонкая"
        self.selected_pizza = "Пепперони"
        self.selected_drink = "Кола"
        self.quantity = 1
        self.box_type = "Картонная коробка"
        self.total_price = 0
        self.order_time = None
        self.order_id = int(time.time() % 10000)  # Простой ID заказа
        self.cooking_time = random.randint(5, 20)  # Случайное время приготовления 5-20 секунд

    def set_size(self, size):
        self.size = size
        return self

    def set_crust(self, crust):
        self.crust = crust
        return self

    def set_selected_pizza(self, pizza):
        self.selected_pizza = pizza
        return self

    def set_selected_drink(self, drink):
        self.selected_drink = drink
        return self

    def set_quantity(self, quantity):
        self.quantity = quantity
        return self

    def set_box_type(self, box_type):
        self.box_type = box_type
        return self

    def calculate_total_price(self):
        # Цена в зависимости от размера
        if self.size == "Маленькая":
            base_price = 400
        elif self.size == "Средняя":
            base_price = 500
        else:  # Большая
            base_price = 600

        # Доплата за сырную корку
        crust_price = 50 if self.crust == "Сырная" else 0

        # Наценка за тип пиццы
        pizza_price = 0
        if self.selected_pizza == "Пепперони":
            pizza_price = 100
        elif self.selected_pizza == "Маргарита":
            pizza_price = 50
        # Вегетарианская - без доплаты

        # Цены на напитки
        drink_price = 0
        if self.selected_drink == "Кола" or self.selected_drink == "Фанта":
            drink_price = 50
        elif self.selected_drink == "Сок":
            drink_price = 40

        # Доплата за термоупаковку
        box_price = 20 if self.box_type == "Термоупаковка" else 0

        # Общая цена
        self.total_price = (base_price + crust_price + pizza_price + drink_price + box_price) * self.quantity

        # Скидка 10% при заказе от 3 пицц
        if self.quantity >= 3:
            self.total_price = int(self.total_price * 0.9)

        return self.total_price

    def __str__(self):
        return (f"Заказ #{self.order_id}\n"
                f"========================\n"
                f"🍕 Пицца: {self.selected_pizza}\n"
                f"📏 Размер: {self.size}\n"
                f"🥖 Корка: {self.crust}\n"
                f"🥤 Напиток: {self.selected_drink}\n"
                f"📦 Упаковка: {self.box_type}\n"
                f"🔢 Количество: {self.quantity}\n"
                f"⏱️ Время приготовления: {self.cooking_time} сек\n"
                f"========================\n"
                f"💰 Итого: {self.total_price} руб.")


# Графический интерфейс с использованием Tkinter
class PizzaOrderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🍕 Пиццерия - Система заказа")
        self.root.geometry("1280x720")
        self.root.configure(bg="#f8f9fa")

        # Установка иконки (если есть файл pizza.ico)
        try:
            self.root.iconbitmap("pizza.ico")
        except:
            pass

        self.order = PizzaOrder()

        # Переменные для интерфейса
        self.size_var = tk.StringVar(value="Средняя")
        self.crust_var = tk.StringVar(value="Тонкая")
        self.pizza_var = tk.StringVar(value="Пепперони")
        self.drink_var = tk.StringVar(value="Кола")
        self.quantity_var = tk.IntVar(value=1)
        self.box_var = tk.StringVar(value="Картонная коробка")

        # Таймер и прогресс-бар
        self.timer_running = False
        self.elapsed_time = 0
        self.total_cooking_time = 10  # Будет обновлено при заказе

        self.create_widgets()

    def create_widgets(self):
        # Очистка предыдущих виджетов
        for widget in self.root.winfo_children():
            widget.destroy()

        # Заголовок
        title_frame = tk.Frame(self.root, bg="#dc3545", height=80)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)

        title_label = tk.Label(title_frame, text="🍕 ДОСТАВКА ПИЦЦЫ",
                               font=("Arial", 28, "bold"),
                               bg="#dc3545", fg="white")
        title_label.pack(expand=True)

        # Основной контейнер
        main_container = tk.Frame(self.root, bg="#f8f9fa", padx=30, pady=20)
        main_container.pack(expand=True, fill=tk.BOTH)

        # Фрейм для левой колонки (выбор блюд)
        left_frame = tk.Frame(main_container, bg="white", relief=tk.RAISED,
                              borderwidth=2, padx=20, pady=20)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        tk.Label(left_frame, text="СОБЕРИТЕ СВОЮ ПИЦЦУ",
                 font=("Arial", 18, "bold"), bg="white").pack(pady=(0, 20))

        # Поле выбора размера
        self.create_option_field(left_frame, "Размер пиццы:", self.size_var,
                                 ["Маленькая", "Средняя", "Большая"])

        # Поле выбора корки
        self.create_option_field(left_frame, "Тип корки:", self.crust_var,
                                 ["Тонкая", "Сырная", "Пан"])

        # Поле выбора пиццы
        self.create_option_field(left_frame, "Вид пиццы:", self.pizza_var,
                                 ["Пепперони", "Маргарита", "Вегетарианская", "Гавайская", "Четыре сыра"])

        # Поле выбора напитка
        self.create_option_field(left_frame, "Напиток:", self.drink_var,
                                 ["Кола", "Фанта", "Сок", "Вода", "Без напитка"])

        # Поле выбора упаковки
        self.create_option_field(left_frame, "Упаковка:", self.box_var,
                                 ["Картонная коробка", "Термоупаковка"])

        # Поле для количества
        quantity_frame = tk.Frame(left_frame, bg="white")
        quantity_frame.pack(pady=15, fill=tk.X)

        tk.Label(quantity_frame, text="Количество:", font=("Arial", 12),
                 bg="white").pack(side=tk.LEFT, padx=(0, 10))

        quantity_spin = tk.Spinbox(quantity_frame, from_=1, to=20,
                                   textvariable=self.quantity_var,
                                   width=8, font=("Arial", 12),
                                   command=self.update_price)
        quantity_spin.pack(side=tk.LEFT)

        # Кнопка обновления цены
        update_btn = tk.Button(quantity_frame, text="🔄 Обновить цену",
                               command=self.update_price,
                               font=("Arial", 10), bg="#6c757d", fg="white",
                               padx=15, pady=5)
        update_btn.pack(side=tk.RIGHT)

        # Фрейм для правой колонки (информация о заказе)
        right_frame = tk.Frame(main_container, bg="white", relief=tk.RAISED,
                               borderwidth=2, padx=20, pady=20)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))

        tk.Label(right_frame, text="ВАШ ЗАКАЗ",
                 font=("Arial", 18, "bold"), bg="white").pack(pady=(0, 20))

        # Отображение деталей заказа
        self.order_details = tk.Text(right_frame, height=12, width=30,
                                     font=("Arial", 11), bg="#f8f9fa",
                                     relief=tk.FLAT, wrap=tk.WORD)
        self.order_details.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        self.order_details.insert(tk.END, "Здесь будет информация о вашем заказе...")
        self.order_details.config(state=tk.DISABLED)

        # Отображение цены
        self.price_frame = tk.Frame(right_frame, bg="#28a745", padx=20, pady=10)
        self.price_frame.pack(fill=tk.X)

        self.price_label = tk.Label(self.price_frame, text="0 руб.",
                                    font=("Arial", 24, "bold"),
                                    bg="#28a745", fg="white")
        self.price_label.pack()

        tk.Label(self.price_frame, text="Общая стоимость",
                 font=("Arial", 10), bg="#28a745", fg="white").pack()

        # Кнопка заказа
        self.order_btn = tk.Button(right_frame, text="🚀 ОФОРМИТЬ ЗАКАЗ",
                                   command=self.confirm_order,
                                   font=("Arial", 14, "bold"),
                                   bg="#ffc107", fg="#212529",
                                   padx=30, pady=15, cursor="hand2")
        self.order_btn.pack(pady=20)

        # Обновляем информацию о заказе
        self.update_order_details()

    def create_option_field(self, parent, label_text, variable, options):
        frame = tk.Frame(parent, bg="white")
        frame.pack(pady=10, fill=tk.X)

        tk.Label(frame, text=label_text, font=("Arial", 12),
                 bg="white", width=15, anchor="w").pack(side=tk.LEFT)

        # Стилизованное выпадающее меню
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Custom.TMenubutton', background='white', borderwidth=1)

        menu = ttk.OptionMenu(frame, variable, options[0], *options,
                              command=lambda x: self.update_order_details())
        menu.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(10, 0))

        return frame

    def update_order_details(self):
        # Обновляем объект заказа
        self.order.set_size(self.size_var.get()) \
            .set_crust(self.crust_var.get()) \
            .set_selected_pizza(self.pizza_var.get()) \
            .set_selected_drink(self.drink_var.get()) \
            .set_quantity(self.quantity_var.get()) \
            .set_box_type(self.box_var.get())

        # Рассчитываем цену
        total_price = self.order.calculate_total_price()

        # Генерируем случайное время приготовления для нового заказа
        self.order.cooking_time = random.randint(5, 20)

        # Обновляем текстовое поле с деталями заказа
        self.order_details.config(state=tk.NORMAL)
        self.order_details.delete(1.0, tk.END)

        details = (f"🍕 {self.order.selected_pizza}\n"
                   f"📏 Размер: {self.order.size}\n"
                   f"🥖 Корка: {self.order.crust}\n"
                   f"🥤 Напиток: {self.order.selected_drink}\n"
                   f"📦 Упаковка: {self.order.box_type}\n"
                   f"🔢 Количество: {self.order.quantity}\n"
                   f"⏱️ Приготовление: {self.order.cooking_time} сек\n\n")

        if self.order.quantity >= 3:
            details += "🎉 Скидка 10% за 3+ пицц!\n\n"

        details += f"💰 Итого: {total_price} руб."

        self.order_details.insert(tk.END, details)
        self.order_details.config(state=tk.DISABLED)

        # Обновляем цену
        self.price_label.config(text=f"{total_price} руб.")

    def update_price(self):
        # Просто обновляем детали заказа (цена пересчитается автоматически)
        self.update_order_details()

    def confirm_order(self):
        # Подтверждение заказа
        confirm_text = (
            f"Вы уверены, что хотите оформить заказ?\n\n"
            f"Пицца: {self.pizza_var.get()}\n"
            f"Размер: {self.size_var.get()}\n"
            f"Корка: {self.crust_var.get()}\n"
            f"Напиток: {self.drink_var.get()}\n"
            f"Количество: {self.quantity_var.get()}\n"
            f"Упаковка: {self.box_var.get()}\n"
            f"Время приготовления: {self.order.cooking_time} сек\n\n"
            f"Общая стоимость: {self.order.total_price} руб."
        )

        confirm = messagebox.askyesno("Подтверждение заказа", confirm_text)

        if confirm:
            self.show_cooking_screen()

    def show_cooking_screen(self):
        # Очищаем текущее окно
        for widget in self.root.winfo_children():
            widget.destroy()

        # Устанавливаем время приготовления для текущего заказа
        self.total_cooking_time = self.order.cooking_time
        self.elapsed_time = 0
        self.timer_running = True

        # Фон экрана приготовления
        cooking_frame = tk.Frame(self.root, bg="#212529")
        cooking_frame.pack(expand=True, fill=tk.BOTH)

        # Анимация пиццы
        self.pizza_emoji = tk.Label(cooking_frame, text="🍕",
                                    font=("Arial", 100), bg="#212529", fg="white")
        self.pizza_emoji.pack(pady=(50, 20))

        # Сообщение
        self.status_label = tk.Label(cooking_frame,
                                     text="Ваша пицца готовится...",
                                     font=("Arial", 24, "bold"),
                                     bg="#212529", fg="white")
        self.status_label.pack(pady=10)

        # Информация о заказе
        info_text = (f"Заказ #{self.order.order_id} | "
                     f"{self.order.selected_pizza} | "
                     f"{self.order.quantity} шт.")
        info_label = tk.Label(cooking_frame, text=info_text,
                              font=("Arial", 14),
                              bg="#212529", fg="#adb5bd")
        info_label.pack(pady=5)

        # Прогресс-бар
        self.progress = ttk.Progressbar(cooking_frame, length=400,
                                        mode='determinate',
                                        style="green.Horizontal.TProgressbar")
        self.progress.pack(pady=30)

        # Таймер
        self.timer_label = tk.Label(cooking_frame,
                                    text=f"0 / {self.total_cooking_time} сек",
                                    font=("Arial", 20, "bold"),
                                    bg="#212529", fg="#20c997")
        self.timer_label.pack(pady=10)

        # Процент выполнения
        self.percent_label = tk.Label(cooking_frame, text="0%",
                                      font=("Arial", 16),
                                      bg="#212529", fg="#6c757d")
        self.percent_label.pack(pady=5)

        # Кнопка для следующего заказа (изначально скрыта)
        self.next_order_frame = tk.Frame(cooking_frame, bg="#212529")
        self.next_order_frame.pack(pady=30)

        self.next_order_btn = tk.Button(self.next_order_frame,
                                        text="✨ СДЕЛАТЬ НОВЫЙ ЗАКАЗ",
                                        command=self.reset_order,
                                        font=("Arial", 14, "bold"),
                                        bg="#28a745", fg="white",
                                        padx=30, pady=15,
                                        state=tk.DISABLED,
                                        cursor="hand2")
        self.next_order_btn.pack()

        # Запускаем таймер
        self.update_timer()

    def update_timer(self):
        if not self.timer_running:
            return

        self.elapsed_time += 1

        # Обновляем прогресс-бар
        progress_value = (self.elapsed_time / self.total_cooking_time) * 100
        self.progress['value'] = progress_value

        # Обновляем таймер
        self.timer_label.config(text=f"{self.elapsed_time} / {self.total_cooking_time} сек")
        self.percent_label.config(text=f"{int(progress_value)}%")

        # Анимация пиццы (меняем эмодзи)
        if self.elapsed_time <= self.total_cooking_time * 0.3:
            self.pizza_emoji.config(text="🫓")  # Тесто
            self.status_label.config(text="Замешиваем тесто...")
        elif self.elapsed_time <= self.total_cooking_time * 0.6:
            self.pizza_emoji.config(text="🧀")  # Сыр
            self.status_label.config(text="Добавляем начинку...")
        elif self.elapsed_time <= self.total_cooking_time * 0.9:
            self.pizza_emoji.config(text="🔥")  # Печь
            self.status_label.config(text="Выпекаем в печи...")
        else:
            self.pizza_emoji.config(text="🍕")  # Готовая пицца

        # Проверяем завершение приготовления
        if self.elapsed_time < self.total_cooking_time:
            # Продолжаем таймер
            self.root.after(1000, self.update_timer)
        else:
            # Завершаем приготовление
            self.status_label.config(text="✅ ПИЦЦА ГОТОВА!")
            self.timer_label.config(text=f"Готово за {self.total_cooking_time} сек!",
                                    fg="#20c997")
            self.percent_label.config(text="100%", fg="#20c997")

            # Показываем сообщение о доставке
            delivery_time = random.randint(10, 30)  # Время доставки
            messagebox.showinfo("Заказ готов!",
                                f"Ваша пицца приготовлена за {self.total_cooking_time} секунд!\n"
                                f"Примерное время доставки: {delivery_time} минут.")

            # Активируем кнопку нового заказа
            self.next_order_btn.config(state=tk.NORMAL, bg="#dc3545")
            self.timer_running = False

    def reset_order(self):
        # Останавливаем таймер
        self.timer_running = False

        # Создаем новый заказ
        self.order = PizzaOrder()

        # Сбрасываем переменные
        self.size_var.set("Средняя")
        self.crust_var.set("Тонкая")
        self.pizza_var.set("Пепперони")
        self.drink_var.set("Кола")
        self.quantity_var.set(1)
        self.box_var.set("Картонная коробка")

        # Пересоздаем основной интерфейс
        self.create_widgets()


# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()

    # Настройка стилей
    style = ttk.Style()
    style.theme_use('clam')

    # Стиль для прогресс-бара
    style.configure("green.Horizontal.TProgressbar",
                    background='#20c997',
                    troughcolor='#495057',
                    bordercolor='#495057',
                    lightcolor='#20c997',
                    darkcolor='#20c997')

    app = PizzaOrderApp(root)
    root.mainloop()