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
        self.order_id = int(time.time() % 10000)
        self.cooking_time = random.randint(5, 20)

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
        # Цены в зависимости от размера
        size_prices = {
            "Маленькая": 400,
            "Средняя": 500,
            "Большая": 600
        }
        base_price = size_prices.get(self.size, 500)

        # Доплата за сырную корку
        crust_price = 50 if self.crust == "Сырная" else 0

        # Наценка за тип пиццы
        pizza_prices = {
            "Пепперони": 100,
            "Маргарита": 50,
            "Вегетарианская": 0,
            "Гавайская": 80,
            "Четыре сыра": 120,
            "Карбонара": 110,
            "Барбекю": 90
        }
        pizza_price = pizza_prices.get(self.selected_pizza, 0)

        # Цены на напитки
        drink_prices = {
            "Кола": 50,
            "Фанта": 50,
            "Сок": 40,
            "Вода": 30,
            "Лимонад": 45,
            "Чай": 35,
            "Кофе": 60
        }
        drink_price = drink_prices.get(self.selected_drink, 0)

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


class TileButton(tk.Frame):
    def __init__(self, parent, text, command=None, emoji="",
                 color="#ffffff", selected_color="#e3f2fd",
                 text_color="#333333", selected_text_color="#1976d2",
                 width=120, height=120):
        super().__init__(parent, bg=color, relief=tk.RAISED,
                         borderwidth=2, width=width, height=height)

        self.text = text
        self.command = command
        self.is_selected = False
        self.normal_color = color
        self.selected_color = selected_color
        self.normal_text_color = text_color
        self.selected_text_color = selected_text_color

        # Создаем эмодзи и текст
        self.emoji_label = tk.Label(self, text=emoji, font=("Arial", 24),
                                    bg=color, fg=text_color)
        self.emoji_label.place(relx=0.5, rely=0.4, anchor=tk.CENTER)

        self.text_label = tk.Label(self, text=text, font=("Arial", 10, "bold"),
                                   bg=color, fg=text_color, wraplength=width - 20)
        self.text_label.place(relx=0.5, rely=0.75, anchor=tk.CENTER)

        # Привязываем события мыши
        self.bind("<Button-1>", self.on_click)
        self.emoji_label.bind("<Button-1>", self.on_click)
        self.text_label.bind("<Button-1>", self.on_click)

        # Изменяем курсор при наведении
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)

    def on_click(self, event=None):
        self.select()
        if self.command:
            self.command(self.text)

    def select(self):
        self.is_selected = True
        self.config(bg=self.selected_color, relief=tk.SUNKEN)
        self.emoji_label.config(bg=self.selected_color, fg=self.selected_text_color)
        self.text_label.config(bg=self.selected_color, fg=self.selected_text_color)

    def deselect(self):
        self.is_selected = False
        self.config(bg=self.normal_color, relief=tk.RAISED)
        self.emoji_label.config(bg=self.normal_color, fg=self.normal_text_color)
        self.text_label.config(bg=self.normal_color, fg=self.normal_text_color)

    def on_enter(self, event=None):
        if not self.is_selected:
            self.config(bg="#f5f5f5")
            self.emoji_label.config(bg="#f5f5f5")
            self.text_label.config(bg="#f5f5f5")

    def on_leave(self, event=None):
        if not self.is_selected:
            self.config(bg=self.normal_color)
            self.emoji_label.config(bg=self.normal_color)
            self.text_label.config(bg=self.normal_color)


class PizzaOrderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🍕 Пиццерия - Система заказа")
        self.root.geometry("1200x700")
        self.root.configure(bg="#f0f2f5")
        self.root.minsize(800, 600)

        # Переменные для управления полноэкранным режимом
        self.fullscreen = False

        # Для отслеживания выбранных плиток
        self.size_tiles = {}
        self.crust_tiles = {}
        self.pizza_tiles = {}
        self.drink_tiles = {}
        self.box_tiles = {}

        # Переменные для выбора
        self.selected_size = tk.StringVar(value="Средняя")
        self.selected_crust = tk.StringVar(value="Тонкая")
        self.selected_pizza = tk.StringVar(value="Пепперони")
        self.selected_drink = tk.StringVar(value="Кола")
        self.selected_box = tk.StringVar(value="Картонная коробка")
        self.quantity_var = tk.IntVar(value=1)

        self.order = PizzaOrder()
        self.timer_running = False

        # Инициализация переменных для виджетов
        self.summary_text = None
        self.total_price_label = None
        self.time_label = None
        self.qty_display = None

        self.create_widgets()
        self.setup_keyboard_shortcuts()

    def setup_keyboard_shortcuts(self):
        """Настройка горячих клавиш"""
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.exit_fullscreen)

    def toggle_fullscreen(self, event=None):
        """Переключение полноэкранного режима"""
        self.fullscreen = not self.fullscreen
        self.root.attributes("-fullscreen", self.fullscreen)
        return "break"

    def exit_fullscreen(self, event=None):
        """Выход из полноэкранного режима"""
        self.fullscreen = False
        self.root.attributes("-fullscreen", False)
        self.root.geometry("1200x700")
        return "break"

    def create_widgets(self):
        # Очистка предыдущих виджетов
        for widget in self.root.winfo_children():
            widget.destroy()

        # Основной контейнер
        main_container = tk.Frame(self.root, bg="#f0f2f5")
        main_container.pack(fill=tk.BOTH, expand=True)

        # Заголовок
        header = tk.Frame(main_container, bg="#d32f2f", height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        header_content = tk.Frame(header, bg="#d32f2f")
        header_content.pack(fill=tk.BOTH, expand=True, padx=20)

        # Кнопка полноэкранного режима
        fullscreen_btn = tk.Button(header_content, text="⛶",
                                   command=self.toggle_fullscreen,
                                   font=("Arial", 14),
                                   bg="#ff5722", fg="white",
                                   relief=tk.FLAT, cursor="hand2",
                                   padx=10)
        fullscreen_btn.pack(side=tk.RIGHT, padx=(0, 10), pady=10)

        # Заголовок
        title_container = tk.Frame(header_content, bg="#d32f2f")
        title_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.title_label = tk.Label(title_container,
                                    text="🍕 СОЗДАЙ СВОЮ ИДЕАЛЬНУЮ ПИЦЦУ",
                                    font=("Arial", 20, "bold"),
                                    bg="#d32f2f", fg="white")
        self.title_label.pack(anchor="w", pady=(10, 0))

        self.subtitle_label = tk.Label(title_container,
                                       text="Выберите компоненты из плиток ниже",
                                       font=("Arial", 11),
                                       bg="#d32f2f", fg="#ffccbc")
        self.subtitle_label.pack(anchor="w", pady=(5, 10))

        # Основной контент с прокруткой
        content_frame = tk.Frame(main_container, bg="#f0f2f5")
        content_frame.pack(fill=tk.BOTH, expand=True)

        # Создаем Canvas для прокрутки
        self.canvas = tk.Canvas(content_frame, bg="#f0f2f5", highlightthickness=0)
        scrollbar = ttk.Scrollbar(content_frame, orient="vertical", command=self.canvas.yview)

        # Фрейм для контента внутри Canvas
        self.scrollable_frame = tk.Frame(self.canvas, bg="#f0f2f5")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas_frame = self.canvas.create_window((0, 0), window=self.scrollable_frame,
                                                      anchor="nw", tags="scrollable_frame")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        # Размещаем Canvas и Scrollbar
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Биндим колесико мыши
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        # Контейнер внутри прокручиваемой области
        inner_container = tk.Frame(self.scrollable_frame, bg="#f0f2f5", padx=20, pady=20)
        inner_container.pack(fill=tk.BOTH, expand=True)

        # Две колонки
        columns_frame = tk.Frame(inner_container, bg="#f0f2f5")
        columns_frame.pack(fill=tk.BOTH, expand=True)

        # Левая колонка - выбор опций (70%)
        left_column = tk.Frame(columns_frame, bg="#f0f2f5")
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # Правая колонка - корзина (30%)
        right_column = tk.Frame(columns_frame, bg="#f0f2f5", width=350)
        right_column.pack(side=tk.RIGHT, fill=tk.BOTH)
        right_column.pack_propagate(False)

        # ===== ЛЕВАЯ КОЛОНКА - ВЫБОР ОПЦИЙ =====

        # Контейнер для левой колонки
        left_content = tk.Frame(left_column, bg="white", relief=tk.RAISED,
                                borderwidth=2, padx=20, pady=20)
        left_content.pack(fill=tk.BOTH, expand=True)

        # 1. Размер пиццы - используем pack с side=LEFT для адаптивности
        size_frame = self.create_section(left_content, "📏 ВЫБЕРИТЕ РАЗМЕР",
                                         bg_color="#e8f5e9")

        size_options = [
            ("Маленькая", "🍕", "25 см", "#c8e6c9"),
            ("Средняя", "🍕🍕", "30 см", "#81c784"),
            ("Большая", "🍕🍕🍕", "35 см", "#4caf50")
        ]

        size_container = tk.Frame(size_frame, bg="#e8f5e9")
        size_container.pack(fill=tk.BOTH, expand=True, pady=10)

        for text, emoji, desc, color in size_options:
            tile_frame = tk.Frame(size_container, bg="#e8f5e9")
            tile_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

            tile = TileButton(tile_frame, text,
                              command=lambda t=text: self.select_size(t),
                              emoji=emoji,
                              color=color,
                              selected_color="#2e7d32",
                              selected_text_color="white",
                              width=140, height=140)
            tile.pack(fill=tk.BOTH, expand=True)

            tk.Label(tile_frame, text=desc, font=("Arial", 9),
                     bg="#e8f5e9", fg="#666").pack(pady=(5, 0))

            self.size_tiles[text] = tile

        # 2. Тип корки
        crust_frame = self.create_section(left_content, "🥖 ВЫБЕРИТЕ ОСНОВУ",
                                          bg_color="#fff3e0")

        crust_options = [
            ("Тонкая", "🥖", "Хрустящая", "#ffecb3"),
            ("Сырная", "🧀", "С сыром", "#ffcc80"),
            ("Пан", "🍞", "Мягкая", "#ffb74d")
        ]

        crust_container = tk.Frame(crust_frame, bg="#fff3e0")
        crust_container.pack(fill=tk.BOTH, expand=True, pady=10)

        for text, emoji, desc, color in crust_options:
            tile_frame = tk.Frame(crust_container, bg="#fff3e0")
            tile_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

            tile = TileButton(tile_frame, text,
                              command=lambda t=text: self.select_crust(t),
                              emoji=emoji,
                              color=color,
                              selected_color="#f57c00",
                              selected_text_color="white",
                              width=140, height=140)
            tile.pack(fill=tk.BOTH, expand=True)

            tk.Label(tile_frame, text=desc, font=("Arial", 9),
                     bg="#fff3e0", fg="#666").pack(pady=(5, 0))

            self.crust_tiles[text] = tile

        # 3. Вид пиццы
        pizza_frame = self.create_section(left_content, "🍅 ВЫБЕРИТЕ ВИД ПИЦЦЫ",
                                          bg_color="#fce4ec")

        pizza_options = [
            ("Пепперони", "🍕", "Острая", 600, "#f8bbd9"),
            ("Маргарита", "🍅", "Классика", 550, "#f48fb1"),
            ("Вегетарианская", "🥦", "Овощная", 500, "#ec407a"),
            ("Гавайская", "🍍", "С ананасами", 580, "#ad1457"),
            ("Четыре сыра", "🧀", "4 сыра", 650, "#880e4f"),
            ("Барбекю", "🥩", "Соус BBQ", 620, "#f06292")
        ]

        pizza_container = tk.Frame(pizza_frame, bg="#fce4ec")
        pizza_container.pack(fill=tk.BOTH, expand=True, pady=10)

        # Используем grid для более точного контроля
        self.pizza_grid = tk.Frame(pizza_container, bg="#fce4ec")
        self.pizza_grid.pack(fill=tk.BOTH, expand=True)

        # Создаем плитки пицц в сетке 2x3
        for i, (text, emoji, desc, price, color) in enumerate(pizza_options):
            row = i // 3  # 2 ряда по 3 колонки
            col = i % 3

            tile_frame = tk.Frame(self.pizza_grid, bg="#fce4ec", padx=5, pady=5)
            tile_frame.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

            # Настраиваем вес для растягивания
            self.pizza_grid.grid_columnconfigure(col, weight=1)
            self.pizza_grid.grid_rowconfigure(row, weight=1)

            tile = TileButton(tile_frame, text,
                              command=lambda t=text: self.select_pizza(t),
                              emoji=emoji,
                              color=color,
                              selected_color="#c2185b",
                              selected_text_color="white",
                              width=120, height=120)
            tile.pack(fill=tk.BOTH, expand=True)

            tk.Label(tile_frame,
                     text=f"{desc}\n{price} руб.",
                     font=("Arial", 9),
                     bg="#fce4ec", fg="#666",
                     justify=tk.CENTER).pack(pady=(5, 0))

            self.pizza_tiles[text] = tile

        # 4. Напитки
        drink_frame = self.create_section(left_content, "🥤 ВЫБЕРИТЕ НАПИТОК",
                                          bg_color="#e3f2fd")

        drink_options = [
            ("Кола", "🥤", "Газир.", 50, "#bbdefb"),
            ("Фанта", "🍊", "Апельсин", 50, "#90caf9"),
            ("Сок", "🧃", "Яблочный", 40, "#64b5f6"),
            ("Вода", "💧", "Без газа", 30, "#42a5f5"),
            ("Лимонад", "🍋", "Домашний", 45, "#2196f3"),
            ("Чай", "🍵", "Зелёный", 35, "#1e88e5")
        ]

        drink_container = tk.Frame(drink_frame, bg="#e3f2fd")
        drink_container.pack(fill=tk.BOTH, expand=True, pady=10)

        # Используем grid для напитков
        self.drink_grid = tk.Frame(drink_container, bg="#e3f2fd")
        self.drink_grid.pack(fill=tk.BOTH, expand=True)

        # Создаем плитки напитков в сетке 2x3
        for i, (text, emoji, desc, price, color) in enumerate(drink_options):
            row = i // 3  # 2 ряда по 3 колонки
            col = i % 3

            tile_frame = tk.Frame(self.drink_grid, bg="#e3f2fd", padx=5, pady=5)
            tile_frame.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

            # Настраиваем вес для растягивания
            self.drink_grid.grid_columnconfigure(col, weight=1)
            self.drink_grid.grid_rowconfigure(row, weight=1)

            tile = TileButton(tile_frame, text,
                              command=lambda t=text: self.select_drink(t),
                              emoji=emoji,
                              color=color,
                              selected_color="#1565c0",
                              selected_text_color="white",
                              width=120, height=120)
            tile.pack(fill=tk.BOTH, expand=True)

            tk.Label(tile_frame,
                     text=f"{desc}\n{price} руб.",
                     font=("Arial", 9),
                     bg="#e3f2fd", fg="#666",
                     justify=tk.CENTER).pack(pady=(5, 0))

            self.drink_tiles[text] = tile

        # 5. Упаковка и количество
        bottom_section = tk.Frame(left_content, bg="white")
        bottom_section.pack(fill=tk.X, pady=(20, 0))

        # Упаковка
        pack_frame = tk.Frame(bottom_section, bg="white")
        pack_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        pack_header = tk.Frame(pack_frame, bg="white")
        pack_header.pack(fill=tk.X)

        tk.Label(pack_header, text="📦 УПАКОВКА",
                 font=("Arial", 12, "bold"), bg="white").pack(anchor=tk.W, pady=(0, 10))

        box_container = tk.Frame(pack_frame, bg="white")
        box_container.pack(fill=tk.X)

        box_options = [
            ("Картонная коробка", "📦", "Стандарт", 0, "#e1bee7"),
            ("Термоупаковка", "🔥", "Термо", 20, "#ce93d8")
        ]

        for text, emoji, desc, price, color in box_options:
            tile_frame = tk.Frame(box_container, bg="white")
            tile_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

            tile = TileButton(tile_frame, text,
                              command=lambda t=text: self.select_box(t),
                              emoji=emoji,
                              color=color,
                              selected_color="#7b1fa2",
                              selected_text_color="white",
                              width=150, height=140)
            tile.pack(fill=tk.BOTH, expand=True)

            tk.Label(tile_frame,
                     text=f"{desc}\n+{price} руб.",
                     font=("Arial", 9),
                     bg="white", fg="#666",
                     justify=tk.CENTER).pack(pady=(5, 0))

            self.box_tiles[text] = tile

        # Количество
        qty_frame = tk.Frame(bottom_section, bg="white")
        qty_frame.pack(side=tk.RIGHT, padx=(20, 0))

        tk.Label(qty_frame, text="🔢 КОЛИЧЕСТВО",
                 font=("Arial", 12, "bold"), bg="white").pack(anchor=tk.W, pady=(0, 10))

        qty_container = tk.Frame(qty_frame, bg="#fff9c4",
                                 relief=tk.RAISED, borderwidth=2,
                                 padx=15, pady=15)
        qty_container.pack()

        tk.Label(qty_container, text="Количество пицц:",
                 font=("Arial", 11), bg="#fff9c4").pack()

        # Спинбокс
        spin_frame = tk.Frame(qty_container, bg="#fff9c4")
        spin_frame.pack(pady=10)

        dec_btn = tk.Button(spin_frame, text="-",
                            font=("Arial", 14, "bold"),
                            command=self.decrement_qty,
                            bg="#ff7043", fg="white",
                            cursor="hand2", width=3)
        dec_btn.pack(side=tk.LEFT, padx=2)

        self.qty_display = tk.Label(spin_frame, text="1",
                                    font=("Arial", 20, "bold"),
                                    bg="white", width=4,
                                    relief=tk.SUNKEN)
        self.qty_display.pack(side=tk.LEFT, padx=2)

        inc_btn = tk.Button(spin_frame, text="+",
                            font=("Arial", 14, "bold"),
                            command=self.increment_qty,
                            bg="#4caf50", fg="white",
                            cursor="hand2", width=3)
        inc_btn.pack(side=tk.LEFT, padx=2)

        update_btn = tk.Button(qty_frame, text="🔄 ОБНОВИТЬ",
                               command=self.update_order_summary,
                               font=("Arial", 10, "bold"),
                               bg="#2196f3", fg="white",
                               padx=15, pady=5, cursor="hand2")
        update_btn.pack(pady=(5, 0))

        # ===== ПРАВАЯ КОЛОНКА - КОРЗИНА =====

        right_panel = tk.Frame(right_column, bg="white",
                               relief=tk.RAISED, borderwidth=2,
                               padx=15, pady=15)
        right_panel.pack(fill=tk.BOTH, expand=True)

        # Заголовок корзины
        cart_header = tk.Frame(right_panel, bg="white")
        cart_header.pack(fill=tk.X, pady=(0, 15))

        tk.Label(cart_header, text="🛒 ВАШ ЗАКАЗ",
                 font=("Arial", 18, "bold"), bg="white").pack(side=tk.LEFT)

        # Кнопка помощи
        help_btn = tk.Button(cart_header, text="?",
                             font=("Arial", 12, "bold"),
                             bg="#9e9e9e", fg="white",
                             relief=tk.FLAT, cursor="hand2",
                             width=2, command=self.show_help)
        help_btn.pack(side=tk.RIGHT)

        # Детали заказа
        summary_container = tk.Frame(right_panel, bg="#f5f5f5",
                                     relief=tk.SUNKEN, borderwidth=1)
        summary_container.pack(fill=tk.BOTH, expand=True, pady=(0, 15))

        self.summary_text = tk.Text(summary_container,
                                    font=("Arial", 10),
                                    bg="white", relief=tk.FLAT,
                                    wrap=tk.WORD, height=12)
        self.summary_text.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)

        # Итоговая цена
        price_frame = tk.Frame(right_panel, bg="#4caf50",
                               padx=15, pady=12)
        price_frame.pack(fill=tk.X)

        self.total_price_label = tk.Label(price_frame, text="0 руб.",
                                          font=("Arial", 22, "bold"),
                                          bg="#4caf50", fg="white")
        self.total_price_label.pack()

        tk.Label(price_frame, text="ОБЩАЯ СТОИМОСТЬ",
                 font=("Arial", 9), bg="#4caf50", fg="#e8f5e9").pack()

        # Кнопка заказа
        self.order_btn = tk.Button(right_panel, text="🚀 ОФОРМИТЬ ЗАКАЗ",
                                   command=self.confirm_order,
                                   font=("Arial", 14, "bold"),
                                   bg="#ff5722", fg="white",
                                   padx=20, pady=12, cursor="hand2")
        self.order_btn.pack(pady=15, fill=tk.X)

        # Информация о времени
        time_frame = tk.Frame(right_panel, bg="#e8eaf6",
                              padx=12, pady=10)
        time_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(time_frame, text="⏱️ Примерное время:",
                 font=("Arial", 9), bg="#e8eaf6").pack(anchor=tk.W)

        self.time_label = tk.Label(time_frame, text="15-20 минут",
                                   font=("Arial", 11, "bold"),
                                   bg="#e8eaf6", fg="#303f9f")
        self.time_label.pack(anchor=tk.W, pady=(3, 0))

        # Подсказки
        tips_frame = tk.Frame(right_panel, bg="#fff8e1",
                              padx=12, pady=8)
        tips_frame.pack(fill=tk.X)

        tk.Label(tips_frame, text="💡 Подсказки:",
                 font=("Arial", 9, "bold"), bg="#fff8e1").pack(anchor=tk.W)

        tips = [
            "• F11 - Полноэкранный режим",
            "• ESC - Выйти из полноэкранного",
            "• Прокручивайте колесиком"
        ]

        for tip in tips:
            tk.Label(tips_frame, text=tip,
                     font=("Arial", 8), bg="#fff8e1", fg="#666").pack(anchor=tk.W)

        # Теперь устанавливаем начальные значения и обновляем
        self.select_size("Средняя")
        self.select_crust("Тонкая")
        self.select_pizza("Пепперони")
        self.select_drink("Кола")
        self.select_box("Картонная коробка")
        self.update_order_summary()

        # Обновляем ширину canvas
        self.root.after(100, self.update_canvas_width)

    def update_canvas_width(self):
        """Обновить ширину canvas"""
        self.canvas.itemconfig(self.canvas_frame, width=self.canvas.winfo_width())

    def _on_mousewheel(self, event):
        """Обработка прокрутки колесиком мыши"""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def create_section(self, parent, title, bg_color):
        """Создание секции"""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill=tk.X, pady=(10, 0))

        # Заголовок секции
        title_frame = tk.Frame(frame, bg=bg_color, height=35)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)

        tk.Label(title_frame, text=title, font=("Arial", 12, "bold"),
                 bg=bg_color, fg="#333").pack(expand=True)

        # Контент секции
        content_frame = tk.Frame(frame, bg=bg_color)
        content_frame.pack(fill=tk.X, pady=(0, 5))

        return content_frame

    def show_help(self):
        """Показать справку"""
        help_text = (
            "🆘 ПОМОЩЬ\n\n"
            "1. Выберите компоненты пиццы из плиток\n"
            "2. Настройте количество пицц\n"
            "3. Посмотрите итоговую цену в правой панели\n"
            "4. Нажмите 'Оформить заказ' для подтверждения\n\n"
            "Интерфейс адаптируется к размеру окна.\n"
            "На маленьких экранах плитки перестраиваются."
        )
        messagebox.showinfo("Помощь", help_text)

    def select_size(self, size):
        self.selected_size.set(size)
        for name, tile in self.size_tiles.items():
            if name == size:
                tile.select()
            else:
                tile.deselect()
        if hasattr(self, 'summary_text') and self.summary_text is not None:
            self.update_order_summary()

    def select_crust(self, crust):
        self.selected_crust.set(crust)
        for name, tile in self.crust_tiles.items():
            if name == crust:
                tile.select()
            else:
                tile.deselect()
        if hasattr(self, 'summary_text') and self.summary_text is not None:
            self.update_order_summary()

    def select_pizza(self, pizza):
        self.selected_pizza.set(pizza)
        for name, tile in self.pizza_tiles.items():
            if name == pizza:
                tile.select()
            else:
                tile.deselect()
        if hasattr(self, 'summary_text') and self.summary_text is not None:
            self.update_order_summary()

    def select_drink(self, drink):
        self.selected_drink.set(drink)
        for name, tile in self.drink_tiles.items():
            if name == drink:
                tile.select()
            else:
                tile.deselect()
        if hasattr(self, 'summary_text') and self.summary_text is not None:
            self.update_order_summary()

    def select_box(self, box):
        self.selected_box.set(box)
        for name, tile in self.box_tiles.items():
            if name == box:
                tile.select()
            else:
                tile.deselect()
        if hasattr(self, 'summary_text') and self.summary_text is not None:
            self.update_order_summary()

    def increment_qty(self):
        current = int(self.qty_display.cget("text"))
        if current < 20:
            current += 1
            self.qty_display.config(text=str(current))
            self.quantity_var.set(current)
            self.update_order_summary()

    def decrement_qty(self):
        current = int(self.qty_display.cget("text"))
        if current > 1:
            current -= 1
            self.qty_display.config(text=str(current))
            self.quantity_var.set(current)
            self.update_order_summary()

    def update_order_summary(self):
        if not hasattr(self, 'summary_text') or self.summary_text is None:
            return

        # Обновляем объект заказа
        self.order.set_size(self.selected_size.get()) \
            .set_crust(self.selected_crust.get()) \
            .set_selected_pizza(self.selected_pizza.get()) \
            .set_selected_drink(self.selected_drink.get()) \
            .set_quantity(self.quantity_var.get()) \
            .set_box_type(self.selected_box.get())

        # Генерируем новое время приготовления
        self.order.cooking_time = random.randint(5, 20)

        # Рассчитываем цену
        total_price = self.order.calculate_total_price()

        # Обновляем текстовое поле
        self.summary_text.config(state=tk.NORMAL)
        self.summary_text.delete(1.0, tk.END)

        # Форматируем текст
        width = self.root.winfo_width()
        if width <= 800:
            # Компактный формат для маленьких экранов
            summary = (
                f"🍕 {self.selected_pizza.get()}\n"
                f"Размер: {self.selected_size.get()}\n"
                f"Основа: {self.selected_crust.get()}\n"
                f"Напиток: {self.selected_drink.get()}\n"
                f"Упаковка: {self.selected_box.get()}\n"
                f"Кол-во: {self.quantity_var.get()} шт.\n"
                f"Время: {self.order.cooking_time} сек\n"
            )
        else:
            # Полный формат для больших экранов
            summary = (
                f"▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰\n"
                f"           ВАШ ЗАКАЗ\n"
                f"▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰\n\n"
                f"🍕 {self.selected_pizza.get()}\n"
                f"   └─ Размер: {self.selected_size.get()}\n"
                f"   └─ Основа: {self.selected_crust.get()}\n\n"
                f"🥤 Напиток: {self.selected_drink.get()}\n\n"
                f"📦 Упаковка: {self.selected_box.get()}\n\n"
                f"🔢 Количество: {self.quantity_var.get()} шт.\n\n"
                f"⏱️ Время готовки: {self.order.cooking_time} сек\n\n"
            )

        if self.quantity_var.get() >= 3:
            summary += "🎉 Скидка 10% за 3+ пицц!\n\n"

        if width > 800:
            summary += f"▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰\n"

        self.summary_text.insert(tk.END, summary)

        # Выделяем заголовок и итог
        if width > 800:
            self.summary_text.tag_add("header", "1.0", "3.0")
            self.summary_text.tag_config("header", font=("Arial", 11, "bold"),
                                         foreground="#d32f2f")
            self.summary_text.tag_add("total", "end-3l", "end")
            self.summary_text.tag_config("total", font=("Arial", 11, "bold"))

        self.summary_text.config(state=tk.DISABLED)

        # Обновляем цену
        if self.total_price_label:
            font_size = 22 if width > 800 else 18
            self.total_price_label.config(text=f"{total_price} руб.",
                                          font=("Arial", font_size, "bold"))

        # Обновляем время доставки
        if self.time_label:
            delivery_time = 15 + self.order.cooking_time // 3
            self.time_label.config(text=f"{delivery_time}-{delivery_time + 5} минут")

    def confirm_order(self):
        confirm_text = (
            f"📋 ПОДТВЕРЖДЕНИЕ ЗАКАЗА\n\n"
            f"Пицца: {self.selected_pizza.get()}\n"
            f"Размер: {self.selected_size.get()}\n"
            f"Основа: {self.selected_crust.get()}\n"
            f"Напиток: {self.selected_drink.get()}\n"
            f"Упаковка: {self.selected_box.get()}\n"
            f"Количество: {self.quantity_var.get()} шт.\n"
            f"Время готовки: {self.order.cooking_time} сек\n\n"
            f"💰 Итого: {self.order.total_price} руб.\n\n"
            f"Подтвердить заказ?"
        )

        confirm = messagebox.askyesno("Подтверждение заказа", confirm_text)

        if confirm:
            self.show_cooking_screen()

    def show_cooking_screen(self):
        # Очищаем окно
        for widget in self.root.winfo_children():
            widget.destroy()

        # Устанавливаем время приготовления
        self.total_cooking_time = self.order.cooking_time
        self.elapsed_time = 0
        self.timer_running = True

        # Адаптивный контейнер для экрана приготовления
        cooking_container = tk.Frame(self.root, bg="#2c3e50")
        cooking_container.pack(fill=tk.BOTH, expand=True)

        # Заголовок
        header = tk.Frame(cooking_container, bg="#34495e", height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        tk.Label(header, text="🍳 ПРИГОТОВЛЕНИЕ ПИЦЦЫ",
                 font=("Arial", 20, "bold"), bg="#34495e", fg="white").pack(expand=True)

        # Основной контент
        content = tk.Frame(cooking_container, bg="#2c3e50", padx=20, pady=20)
        content.pack(fill=tk.BOTH, expand=True)

        # Вертикальная или горизонтальная компоновка в зависимости от размера
        width = self.root.winfo_width()
        if width < 1000:
            # Вертикальная компоновка для узких экранов
            # Анимация
            anim_frame = tk.Frame(content, bg="#2c3e50")
            anim_frame.pack(fill=tk.X, pady=(0, 20))

            self.pizza_emoji = tk.Label(anim_frame, text="🍕",
                                        font=("Arial", 80), bg="#2c3e50", fg="white")
            self.pizza_emoji.pack()

            self.status_label = tk.Label(anim_frame,
                                         text="Подготовка ингредиентов...",
                                         font=("Arial", 16),
                                         bg="#2c3e50", fg="#ecf0f1")
            self.status_label.pack(pady=(10, 0))

            # Прогресс
            progress_frame = tk.Frame(content, bg="#2c3e50")
            progress_frame.pack(fill=tk.BOTH, expand=True)
        else:
            # Горизонтальная компоновка для широких экранов
            # Левая часть - анимация
            left_anim = tk.Frame(content, bg="#2c3e50")
            left_anim.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

            self.pizza_emoji = tk.Label(left_anim, text="🍕",
                                        font=("Arial", 120), bg="#2c3e50", fg="white")
            self.pizza_emoji.pack(pady=20)

            self.status_label = tk.Label(left_anim,
                                         text="Подготовка ингредиентов...",
                                         font=("Arial", 18),
                                         bg="#2c3e50", fg="#ecf0f1")
            self.status_label.pack()

            # Правая часть - прогресс
            progress_frame = tk.Frame(content, bg="#2c3e50", width=350)
            progress_frame.pack(side=tk.RIGHT, fill=tk.Y)
            progress_frame.pack_propagate(False)

        # Информация о заказе
        info_frame = tk.Frame(progress_frame, bg="#34495e", padx=15, pady=15)
        info_frame.pack(fill=tk.X, pady=(0, 15))

        tk.Label(info_frame, text="📋 ДЕТАЛИ ЗАКАЗА",
                 font=("Arial", 14, "bold"), bg="#34495e", fg="white").pack(anchor=tk.W)

        details = (
            f"Заказ #{self.order.order_id}\n"
            f"Пицца: {self.selected_pizza.get()}\n"
            f"Количество: {self.quantity_var.get()} шт."
        )

        tk.Label(info_frame, text=details, font=("Arial", 11),
                 bg="#34495e", fg="#bdc3c7", justify=tk.LEFT).pack(anchor=tk.W, pady=(8, 0))

        # Прогресс-бар
        progress_bar_frame = tk.Frame(progress_frame, bg="#2c3e50")
        progress_bar_frame.pack(fill=tk.X, pady=10)

        tk.Label(progress_bar_frame, text="ПРОГРЕСС",
                 font=("Arial", 12, "bold"), bg="#2c3e50", fg="#ecf0f1").pack(anchor=tk.W)

        self.progress_bar = ttk.Progressbar(progress_bar_frame, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=10)

        # Таймер
        timer_frame = tk.Frame(progress_frame, bg="#2c3e50")
        timer_frame.pack(fill=tk.X, pady=10)

        self.timer_display = tk.Label(timer_frame,
                                      text=f"0:{self.total_cooking_time:02d}",
                                      font=("Arial", 24, "bold"),
                                      bg="#2c3e50", fg="#3498db")
        self.timer_display.pack()

        tk.Label(timer_frame, text="Осталось времени",
                 font=("Arial", 10), bg="#2c3e50", fg="#95a5a6").pack()

        # Этапы приготовления
        stages_frame = tk.Frame(progress_frame, bg="#2c3e50")
        stages_frame.pack(fill=tk.X, pady=15)

        self.stages = [
            "📝 Принят в работу",
            "🥖 Готовим тесто",
            "🍅 Добавляем начинку",
            "🧀 Посыпаем сыром",
            "🔥 Выпекаем в печи",
            "✅ Готово!"
        ]

        self.stage_labels = []
        for i, stage in enumerate(self.stages):
            label = tk.Label(stages_frame, text=f"○ {stage}",
                             font=("Arial", 10), bg="#2c3e50", fg="#7f8c8d",
                             anchor="w")
            label.pack(fill=tk.X, pady=2)
            self.stage_labels.append(label)

        # Кнопка нового заказа
        self.next_btn = tk.Button(progress_frame,
                                  text="✨ НОВЫЙ ЗАКАЗ",
                                  command=self.reset_order,
                                  font=("Arial", 12, "bold"),
                                  bg="#e74c3c", fg="white",
                                  padx=20, pady=10,
                                  state=tk.DISABLED,
                                  cursor="hand2")
        self.next_btn.pack(pady=20, fill=tk.X)

        # Запускаем таймер
        self.update_cooking_timer()

    def update_cooking_timer(self):
        if not self.timer_running:
            return

        self.elapsed_time += 1
        time_left = self.total_cooking_time - self.elapsed_time

        # Обновляем таймер
        self.timer_display.config(text=f"0:{time_left:02d}")

        # Обновляем прогресс-бар
        progress = (self.elapsed_time / self.total_cooking_time) * 100
        self.progress_bar['value'] = progress

        # Обновляем этапы
        stage_index = min(int(progress / 20), len(self.stages) - 1)
        for i in range(len(self.stage_labels)):
            if i <= stage_index:
                self.stage_labels[i].config(fg="#2ecc71",
                                            text=f"✓ {self.stages[i]}")
            else:
                self.stage_labels[i].config(fg="#7f8c8d",
                                            text=f"○ {self.stages[i]}")

        # Анимация и статус
        if progress < 20:
            self.pizza_emoji.config(text="📝")
            self.status_label.config(text="Принимаем заказ...")
        elif progress < 40:
            self.pizza_emoji.config(text="🥖")
            self.status_label.config(text="Замешиваем тесто...")
        elif progress < 60:
            self.pizza_emoji.config(text="🍅")
            self.status_label.config(text="Добавляем начинку...")
        elif progress < 80:
            self.pizza_emoji.config(text="🧀")
            self.status_label.config(text="Посыпаем сыром...")
        elif progress < 100:
            self.pizza_emoji.config(text="🔥")
            self.status_label.config(text="Выпекаем в печи...")

        # Проверяем завершение
        if self.elapsed_time < self.total_cooking_time:
            self.root.after(1000, self.update_cooking_timer)
        else:
            # Завершаем приготовление
            self.pizza_emoji.config(text="✅")
            self.status_label.config(text="ПИЦЦА ГОТОВА!")
            self.timer_display.config(text="ГОТОВО!", fg="#2ecc71")
            self.progress_bar['value'] = 100

            # Показываем сообщение
            messagebox.showinfo("Готово!",
                                f"🎉 Ваша пицца приготовлена!\n"
                                f"Время приготовления: {self.total_cooking_time} секунд\n"
                                f"Приятного аппетита!")

            # Активируем кнопку
            self.next_btn.config(state=tk.NORMAL, bg="#27ae60")
            self.timer_running = False

    def reset_order(self):
        self.timer_running = False
        self.order = PizzaOrder()

        # Создаем новый интерфейс
        self.create_widgets()


if __name__ == "__main__":
    root = tk.Tk()

    # Настройка стилей
    style = ttk.Style()
    style.theme_use('clam')

    # Стиль для прогресс-бара
    style.configure("TProgressbar",
                    background='#3498db',
                    troughcolor='#34495e',
                    bordercolor='#34495e',
                    lightcolor='#3498db',
                    darkcolor='#3498db')

    app = PizzaOrderApp(root)

    # Центрирование окна
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')

    root.mainloop()