import tkinter as tk
from tkinter import messagebox, ttk
import time
import random
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from dataclasses import dataclass
from copy import deepcopy


# ============================================
# ПАТТЕРН ФАБРИКА (Factory)
# ============================================

class PizzaComponent(ABC):
    """Абстрактный класс для компонентов пиццы"""

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_price(self) -> int:
        pass

    @abstractmethod
    def get_description(self) -> str:
        pass


class SizeComponent(PizzaComponent):
    """Компонент - размер пиццы"""

    def __init__(self, name: str, price: int, diameter: str):
        self._name = name
        self._price = price
        self._diameter = diameter

    def get_name(self) -> str:
        return self._name

    def get_price(self) -> int:
        return self._price

    def get_description(self) -> str:
        return f"{self._diameter} см"

    def get_diameter(self) -> str:
        return self._diameter


class CrustComponent(PizzaComponent):
    """Компонент - тип корки"""

    def __init__(self, name: str, price: int, description: str):
        self._name = name
        self._price = price
        self._description = description

    def get_name(self) -> str:
        return self._name

    def get_price(self) -> int:
        return self._price

    def get_description(self) -> str:
        return self._description


class PizzaTypeComponent(PizzaComponent):
    """Компонент - тип пиццы"""

    def __init__(self, name: str, base_price: int, description: str, ingredients: List[str]):
        self._name = name
        self._base_price = base_price
        self._description = description
        self._ingredients = ingredients

    def get_name(self) -> str:
        return self._name

    def get_price(self) -> int:
        return self._base_price

    def get_description(self) -> str:
        return self._description

    def get_ingredients(self) -> List[str]:
        return self._ingredients


class DrinkComponent(PizzaComponent):
    """Компонент - напиток"""

    def __init__(self, name: str, price: int, volume: str):
        self._name = name
        self._price = price
        self._volume = volume

    def get_name(self) -> str:
        return self._name

    def get_price(self) -> int:
        return self._price

    def get_description(self) -> str:
        return f"{self._volume} мл"

    def get_volume(self) -> str:
        return self._volume


class PackagingComponent(PizzaComponent):
    """Компонент - упаковка"""

    def __init__(self, name: str, price: int, description: str):
        self._name = name
        self._price = price
        self._description = description

    def get_name(self) -> str:
        return self._name

    def get_price(self) -> int:
        return self._price

    def get_description(self) -> str:
        return self._description


class ComponentFactory:
    """Фабрика для создания компонентов пиццы"""

    @staticmethod
    def create_size(name: str) -> SizeComponent:
        sizes = {
            "Маленькая": ("25 см", 400),
            "Средняя": ("30 см", 500),
            "Большая": ("35 см", 600)
        }
        diameter, price = sizes.get(name, ("30 см", 500))
        return SizeComponent(name, price, diameter)

    @staticmethod
    def create_crust(name: str) -> CrustComponent:
        crusts = {
            "Тонкая": ("Хрустящая", 0),
            "Сырная": ("С сыром по краям", 50),
            "Пан": ("Мягкая и пышная", 0)
        }
        description, price = crusts.get(name, ("Тонкая", 0))
        return CrustComponent(name, price, description)

    @staticmethod
    def create_pizza_type(name: str) -> PizzaTypeComponent:
        pizzas = {
            "Пепперони": ("Острая колбаса", 600, ["пепперони", "сыр", "томатный соус"]),
            "Маргарита": ("Помидоры и сыр", 550, ["моцарелла", "томаты", "базилик"]),
            "Вегетарианская": ("Овощная", 500, ["перец", "лук", "грибы", "оливки"]),
            "Гавайская": ("С ананасами", 580, ["ветчина", "ананасы", "сыр"]),
            "Четыре сыра": ("4 вида сыра", 650, ["моцарелла", "горгонзола", "пармезан", "фонтина"]),
            "Барбекю": ("Соус BBQ", 620, ["курица", "лук", "соус BBQ"])
        }
        description, price, ingredients = pizzas.get(name, ("Пепперони", 600, []))
        return PizzaTypeComponent(name, price, description, ingredients)

    @staticmethod
    def create_drink(name: str) -> DrinkComponent:
        drinks = {
            "Кола": ("500 мл", 50),
            "Фанта": ("500 мл", 50),
            "Сок": ("330 мл", 40),
            "Вода": ("500 мл", 30),
            "Лимонад": ("330 мл", 45),
            "Чай": ("300 мл", 35)
        }
        volume, price = drinks.get(name, ("500 мл", 50))
        return DrinkComponent(name, price, volume)

    @staticmethod
    def create_packaging(name: str) -> PackagingComponent:
        packaging = {
            "Картонная коробка": ("Стандартная упаковка", 0),
            "Термоупаковка": ("Сохраняет тепло", 20)
        }
        description, price = packaging.get(name, ("Картонная коробка", 0))
        return PackagingComponent(name, price, description)


# ============================================
# ПАТТЕРН КОМПОНОВЩИК (Composite)
# ============================================

class OrderComponent(ABC):
    """Абстрактный компонент заказа (паттерн Компоновщик)"""

    @abstractmethod
    def get_price(self) -> int:
        pass

    @abstractmethod
    def get_description(self) -> str:
        pass

    @abstractmethod
    def accept(self, visitor: 'OrderVisitor') -> Any:
        pass


class PizzaComposite(OrderComponent):
    """Составная часть - пицца с компонентами"""

    def __init__(self):
        self.components: List[PizzaComponent] = []
        self.quantity: int = 1

    def add_component(self, component: PizzaComponent):
        self.components.append(component)

    def remove_component(self, component: PizzaComponent):
        if component in self.components:
            self.components.remove(component)

    def get_price(self) -> int:
        total = sum(comp.get_price() for comp in self.components)
        return total * self.quantity

    def get_description(self) -> str:
        descriptions = []
        for comp in self.components:
            if isinstance(comp, PizzaTypeComponent):
                descriptions.append(f"🍕 {comp.get_name()}: {comp.get_description()}")
            elif isinstance(comp, SizeComponent):
                descriptions.append(f"📏 Размер: {comp.get_name()} ({comp.get_description()})")
            elif isinstance(comp, CrustComponent):
                descriptions.append(f"🥖 Корка: {comp.get_name()} ({comp.get_description()})")
        if self.quantity > 1:
            descriptions.append(f"Количество: {self.quantity} шт.")
        return "\n".join(descriptions)

    def accept(self, visitor: 'OrderVisitor') -> Any:
        return visitor.visit_pizza(self)

    def get_components_by_type(self, component_type: type) -> List[PizzaComponent]:
        return [comp for comp in self.components if isinstance(comp, component_type)]

    def get_pizza_type(self) -> PizzaTypeComponent:
        types = self.get_components_by_type(PizzaTypeComponent)
        return types[0] if types else None

    def get_size(self) -> SizeComponent:
        sizes = self.get_components_by_type(SizeComponent)
        return sizes[0] if sizes else None

    def get_crust(self) -> CrustComponent:
        crusts = self.get_components_by_type(CrustComponent)
        return crusts[0] if crusts else None


class OrderComposite(OrderComponent):
    """Составной заказ (может содержать пиццы, напитки и т.д.)"""

    def __init__(self):
        self.items: List[OrderComponent] = []
        self.order_id: int = int(time.time() % 10000)
        self.order_time: time.struct_time = time.localtime()
        self.cooking_time: int = random.randint(5, 20)

    def add_item(self, item: OrderComponent):
        self.items.append(item)

    def remove_item(self, item: OrderComponent):
        if item in self.items:
            self.items.remove(item)

    def get_price(self) -> int:
        return sum(item.get_price() for item in self.items)

    def get_description(self) -> str:
        descriptions = [f"Заказ #{self.order_id}"]
        descriptions.append(f"Время заказа: {time.strftime('%H:%M:%S', self.order_time)}")
        for i, item in enumerate(self.items, 1):
            descriptions.append(f"\n{i}. {item.get_description()}")
        descriptions.append(f"\n⏱️ Время приготовления: {self.cooking_time} мин")
        descriptions.append(f"💰 Общая стоимость: {self.get_price()} руб.")
        return "\n".join(descriptions)

    def accept(self, visitor: 'OrderVisitor') -> Any:
        return visitor.visit_order(self)

    def get_items(self) -> List[OrderComponent]:
        return self.items


# ============================================
# ПАТТЕРН НАБЛЮДАТЕЛЬ (Observer)
# ============================================

class OrderObserver(ABC):
    """Абстрактный наблюдатель за заказом"""

    @abstractmethod
    def update(self, subject: 'OrderSubject', event: str, data: Any = None):
        pass


class OrderSubject:
    """Субъект, за которым можно наблюдать"""

    def __init__(self):
        self._observers: List[OrderObserver] = []

    def attach(self, observer: OrderObserver):
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: OrderObserver):
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, event: str, data: Any = None):
        for observer in self._observers:
            observer.update(self, event, data)


class OrderStatusObserver(OrderObserver):
    """Наблюдатель за статусом заказа"""

    def __init__(self, name: str):
        self.name = name
        self.logs: List[str] = []

    def update(self, subject: OrderSubject, event: str, data: Any = None):
        timestamp = time.strftime("%H:%M:%S")
        message = f"[{timestamp}] {event}"
        if data:
            message += f": {data}"
        self.logs.append(message)
        print(f"{self.name}: {message}")

    def get_logs(self) -> List[str]:
        return self.logs


class PriceChangeObserver(OrderObserver):
    """Наблюдатель за изменением цены"""

    def __init__(self):
        self.price_history: List[Dict[str, Any]] = []

    def update(self, subject: OrderSubject, event: str, data: Any = None):
        if event == "price_changed":
            self.price_history.append({
                "timestamp": time.time(),
                "price": data,
                "description": "Изменение цены заказа"
            })


# ============================================
# ПАТТЕРН ДЕКОРАТОР (Decorator)
# ============================================

class OrderDecorator(OrderComponent):
    """Базовый декоратор для заказа"""

    def __init__(self, component: OrderComponent):
        self._component = component

    def get_price(self) -> int:
        return self._component.get_price()

    def get_description(self) -> str:
        return self._component.get_description()

    def accept(self, visitor: 'OrderVisitor') -> Any:
        return self._component.accept(visitor)


class DiscountDecorator(OrderDecorator):
    """Декоратор для скидок"""

    def __init__(self, component: OrderComponent, discount_percent: int):
        super().__init__(component)
        self.discount_percent = discount_percent

    def get_price(self) -> int:
        original_price = self._component.get_price()
        discount = original_price * self.discount_percent // 100
        return original_price - discount

    def get_description(self) -> str:
        return (f"{self._component.get_description()}\n"
                f"🎉 Скидка {self.discount_percent}% применена!")


class UrgentOrderDecorator(OrderDecorator):
    """Декоратор для срочных заказов"""

    def __init__(self, component: OrderComponent, urgent_fee: int = 100):
        super().__init__(component)
        self.urgent_fee = urgent_fee

    def get_price(self) -> int:
        return self._component.get_price() + self.urgent_fee

    def get_description(self) -> str:
        return (f"{self._component.get_description()}\n"
                f"⚡ Срочный заказ! Доплата: {self.urgent_fee} руб.")


class GiftDecorator(OrderDecorator):
    """Декоратор для подарков"""

    def __init__(self, component: OrderComponent, gift: str = "Соус бесплатно"):
        super().__init__(component)
        self.gift = gift

    def get_description(self) -> str:
        return f"{self._component.get_description()}\n🎁 Подарок: {self.gift}"


# ============================================
# ПАТТЕРН СТРАТЕГИЯ (Strategy)
# ============================================

class PricingStrategy(ABC):
    """Стратегия ценообразования"""

    @abstractmethod
    def calculate_price(self, base_price: int, quantity: int) -> int:
        pass


class StandardPricingStrategy(PricingStrategy):
    """Стандартная стратегия ценообразования"""

    def calculate_price(self, base_price: int, quantity: int) -> int:
        return base_price * quantity


class BulkDiscountStrategy(PricingStrategy):
    """Стратегия скидок за опт"""

    def __init__(self, discount_percent: int = 10, min_quantity: int = 3):
        self.discount_percent = discount_percent
        self.min_quantity = min_quantity

    def calculate_price(self, base_price: int, quantity: int) -> int:
        total = base_price * quantity
        if quantity >= self.min_quantity:
            discount = total * self.discount_percent // 100
            return total - discount
        return total


class HappyHourStrategy(PricingStrategy):
    """Стратегия счастливых часов"""

    def __init__(self, discount_percent: int = 20):
        self.discount_percent = discount_percent

    def calculate_price(self, base_price: int, quantity: int) -> int:
        total = base_price * quantity
        # Проверяем, счастливый ли час (например, с 14 до 16)
        current_hour = time.localtime().tm_hour
        if 14 <= current_hour < 16:
            discount = total * self.discount_percent // 100
            return total - discount
        return total


class PricingContext:
    """Контекст для стратегии ценообразования"""

    def __init__(self, strategy: PricingStrategy = None):
        self._strategy = strategy or StandardPricingStrategy()

    def set_strategy(self, strategy: PricingStrategy):
        self._strategy = strategy

    def calculate_price(self, base_price: int, quantity: int) -> int:
        return self._strategy.calculate_price(base_price, quantity)


# ============================================
# ПАТТЕРН ПОСЕТИТЕЛЬ (Visitor)
# ============================================

class OrderVisitor(ABC):
    """Посетитель для обработки компонентов заказа"""

    @abstractmethod
    def visit_pizza(self, pizza: PizzaComposite) -> Any:
        pass

    @abstractmethod
    def visit_order(self, order: OrderComposite) -> Any:
        pass


class PriceCalculatorVisitor(OrderVisitor):
    """Посетитель для расчета цены с учетом разных правил"""

    def visit_pizza(self, pizza: PizzaComposite) -> int:
        base_price = sum(comp.get_price() for comp in pizza.components)
        return base_price * pizza.quantity

    def visit_order(self, order: OrderComposite) -> int:
        total = 0
        for item in order.items:
            if isinstance(item, OrderDecorator):
                total += item.get_price()
            else:
                total += item.accept(self)
        return total


class DescriptionVisitor(OrderVisitor):
    """Посетитель для генерации описания"""

    def visit_pizza(self, pizza: PizzaComposite) -> str:
        descriptions = []
        for comp in pizza.components:
            if isinstance(comp, PizzaTypeComponent):
                descriptions.append(f"🍕 {comp.get_name()}")
                descriptions.append(f"   Ингредиенты: {', '.join(comp.get_ingredients())}")
            elif isinstance(comp, SizeComponent):
                descriptions.append(f"   Размер: {comp.get_name()} ({comp.get_description()})")
            elif isinstance(comp, CrustComponent):
                descriptions.append(f"   Корка: {comp.get_name()}")

        if pizza.quantity > 1:
            descriptions.append(f"   Количество: {pizza.quantity} шт.")

        return "\n".join(descriptions)

    def visit_order(self, order: OrderComposite) -> str:
        descriptions = [f"Заказ #{order.order_id}"]
        descriptions.append(f"Время заказа: {time.strftime('%H:%M:%S', order.order_time)}")
        descriptions.append(f"Время приготовления: {order.cooking_time} мин")
        descriptions.append("\nСостав заказа:")

        for i, item in enumerate(order.items, 1):
            if isinstance(item, OrderDecorator):
                descriptions.append(f"\n{i}. Декорированный заказ:")
                descriptions.append(item.get_description())
            else:
                descriptions.append(f"\n{i}. {item.accept(self)}")

        descriptions.append(f"\n💰 Общая стоимость: {order.get_price()} руб.")
        return "\n".join(descriptions)


# ============================================
# ПАТТЕРН СОСТОЯНИЕ (State)
# ============================================

class OrderState(ABC):
    """Состояние заказа"""

    @abstractmethod
    def process(self, order: 'OrderContext'):
        pass

    @abstractmethod
    def get_status(self) -> str:
        pass


class NewOrderState(OrderState):
    def process(self, order: 'OrderContext'):
        order.set_state(ProcessingState())

    def get_status(self) -> str:
        return "🆕 Новый заказ"


class ProcessingState(OrderState):
    def process(self, order: 'OrderContext'):
        order.set_state(CookingState())

    def get_status(self) -> str:
        return "⚙️ В обработке"


class CookingState(OrderState):
    def process(self, order: 'OrderContext'):
        order.set_state(ReadyState())

    def get_status(self) -> str:
        return "👨‍🍳 Готовится"


class ReadyState(OrderState):
    def process(self, order: 'OrderContext'):
        order.set_state(DeliveredState())

    def get_status(self) -> str:
        return "✅ Готов"


class DeliveredState(OrderState):
    def get_status(self) -> str:
        return "🚚 Доставлен"


class OrderContext:
    """Контекст для паттерна Состояние"""

    def __init__(self, order_id: int):
        self._state = NewOrderState()
        self.order_id = order_id
        self.status_history = []

    def set_state(self, state: OrderState):
        self._state = state
        self.status_history.append((time.time(), state.get_status()))

    def process(self):
        self._state.process(self)

    def get_status(self) -> str:
        return self._state.get_status()

    def get_status_history(self):
        return self.status_history


# ============================================
# ГРАФИЧЕСКИЙ ИНТЕРФЕЙС
# ============================================

class TileButton(tk.Frame):
    """Плитка для выбора компонентов"""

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
        self.width = width
        self.height = height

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

    def update_size(self, width, height):
        """Обновить размер плитки"""
        self.width = width
        self.height = height
        self.config(width=width, height=height)
        self.text_label.config(wraplength=width - 20)


class PizzaOrderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🍕 Пиццерия - Паттерны проектирования")
        self.root.geometry("1200x700")
        self.root.configure(bg="#f0f2f5")
        self.root.minsize(900, 600)

        # Настройка адаптивности
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Инициализация паттернов
        self.factory = ComponentFactory()
        self.order_subject = OrderSubject()
        self.pricing_context = PricingContext()
        self.description_visitor = DescriptionVisitor()
        self.price_visitor = PriceCalculatorVisitor()

        # Наблюдатели
        self.status_observer = OrderStatusObserver("Статус заказа")
        self.price_observer = PriceChangeObserver()
        self.order_subject.attach(self.status_observer)
        self.order_subject.attach(self.price_observer)

        # Текущий заказ
        self.current_pizza = None
        self.current_order = OrderComposite()
        self.decorated_order = None

        # Контекст состояния заказа
        self.order_state_context = OrderContext(self.current_order.order_id)

        # Для отслеживания выбранных плиток
        self.size_tiles = {}
        self.crust_tiles = {}
        self.pizza_tiles = {}

        # Переменные для выбора
        self.selected_size = tk.StringVar(value="Средняя")
        self.selected_crust = tk.StringVar(value="Тонкая")
        self.selected_pizza = tk.StringVar(value="Пепперони")
        self.selected_drink = tk.StringVar(value="Кола")
        self.selected_box = tk.StringVar(value="Картонная коробка")
        self.quantity_var = tk.IntVar(value=1)
        self.pricing_strategy_var = tk.StringVar(value="standard")
        self.urgent_var = tk.BooleanVar(value=False)
        self.gift_var = tk.BooleanVar(value=False)

        # Для отображения заказа
        self.order_items_list = []

        self.timer_running = False

        # Защита от рекурсии при изменении размера
        self.resize_timer = None
        self.resize_scheduled = False

        # Инициализация переменных для виджетов
        self.summary_text = None
        self.order_text_widget = None
        self.total_price_label = None
        self.time_label = None
        self.qty_display = None
        self.log_text = None

        self.create_widgets()

    def create_widgets(self):
        # Очистка предыдущих виджетов
        for widget in self.root.winfo_children():
            widget.destroy()

        # Основной контейнер с адаптивностью
        main_container = tk.Frame(self.root, bg="#f0f2f5")
        main_container.pack(fill=tk.BOTH, expand=True)
        main_container.grid_rowconfigure(0, weight=1)
        main_container.grid_columnconfigure(0, weight=1)

        # Заголовок
        header = tk.Frame(main_container, bg="#2196F3", height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        header_content = tk.Frame(header, bg="#2196F3")
        header_content.pack(fill=tk.BOTH, expand=True, padx=20)

        # Заголовок
        title_container = tk.Frame(header_content, bg="#2196F3")
        title_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.title_label = tk.Label(title_container,
                                    text="🍕 ПАТТЕРНЫ ПРОЕКТИРОВАНИЯ В ДЕЙСТВИИ",
                                    font=("Arial", 18, "bold"),
                                    bg="#2196F3", fg="white")
        self.title_label.pack(anchor="w", pady=(10, 0))

        self.subtitle_label = tk.Label(title_container,
                                       text="Фабрика + Компоновщик + Наблюдатель + Декоратор + Стратегия + Состояние",
                                       font=("Arial", 10),
                                       bg="#2196F3", fg="#E3F2FD")
        self.subtitle_label.pack(anchor="w", pady=(5, 10))

        # Основной контент с прокруткой и адаптивностью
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

        # Три колонки с адаптивностью
        columns_frame = tk.Frame(inner_container, bg="#f0f2f5")
        columns_frame.pack(fill=tk.BOTH, expand=True)

        # Левая колонка - выбор опций (50%)
        left_column = tk.Frame(columns_frame, bg="#f0f2f5")
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # Средняя колонка - корзина (30%)
        middle_column = tk.Frame(columns_frame, bg="#f0f2f5", width=350)
        middle_column.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10))
        middle_column.pack_propagate(False)

        # Правая колонка - логи и стратегии (20%)
        right_column = tk.Frame(columns_frame, bg="#f0f2f5", width=300)
        right_column.pack(side=tk.RIGHT, fill=tk.BOTH)
        right_column.pack_propagate(False)

        # ===== ЛЕВАЯ КОЛОНКА - ВЫБОР ОПЦИЙ (ФАБРИКА) =====

        left_content = tk.Frame(left_column, bg="white", relief=tk.RAISED,
                                borderwidth=2, padx=20, pady=20)
        left_content.pack(fill=tk.BOTH, expand=True)

        # Паттерн Фабрика в действии
        factory_label = tk.Label(left_content, text="🏭 ПАТТЕРН ФАБРИКА",
                                 font=("Arial", 14, "bold"), bg="white", fg="#2196F3")
        factory_label.pack(anchor="w", pady=(0, 10))

        # 1. Размер пиццы
        size_frame = self.create_section(left_content, "📏 ВЫБЕРИТЕ РАЗМЕР",
                                         bg_color="#E8F5E9")

        size_options = [
            ("Маленькая", "🍕", "#C8E6C9"),
            ("Средняя", "🍕🍕", "#81C784"),
            ("Большая", "🍕🍕🍕", "#4CAF50")
        ]

        size_container = tk.Frame(size_frame, bg="#E8F5E9")
        size_container.pack(fill=tk.BOTH, expand=True, pady=10)

        for text, emoji, color in size_options:
            tile_frame = tk.Frame(size_container, bg="#E8F5E9")
            tile_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

            tile = TileButton(tile_frame, text,
                              command=lambda t=text: self.select_size(t),
                              emoji=emoji,
                              color=color,
                              selected_color="#2E7D32",
                              selected_text_color="white",
                              width=120, height=120)
            tile.pack(fill=tk.BOTH, expand=True)

            # Используем Фабрику для получения описания
            size_component = self.factory.create_size(text)
            tk.Label(tile_frame, text=size_component.get_description(),
                     font=("Arial", 9), bg="#E8F5E9", fg="#666").pack(pady=(5, 0))

            self.size_tiles[text] = tile

        # 2. Тип корки
        crust_frame = self.create_section(left_content, "🥖 ВЫБЕРИТЕ ОСНОВУ",
                                          bg_color="#FFF3E0")

        crust_options = [
            ("Тонкая", "🥖", "#FFECB3"),
            ("Сырная", "🧀", "#FFCC80"),
            ("Пан", "🍞", "#FFB74D")
        ]

        crust_container = tk.Frame(crust_frame, bg="#FFF3E0")
        crust_container.pack(fill=tk.BOTH, expand=True, pady=10)

        for text, emoji, color in crust_options:
            tile_frame = tk.Frame(crust_container, bg="#FFF3E0")
            tile_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

            tile = TileButton(tile_frame, text,
                              command=lambda t=text: self.select_crust(t),
                              emoji=emoji,
                              color=color,
                              selected_color="#F57C00",
                              selected_text_color="white",
                              width=120, height=120)
            tile.pack(fill=tk.BOTH, expand=True)

            crust_component = self.factory.create_crust(text)
            tk.Label(tile_frame, text=crust_component.get_description(),
                     font=("Arial", 9), bg="#FFF3E0", fg="#666").pack(pady=(5, 0))

            self.crust_tiles[text] = tile

        # 3. Вид пиццы (с адаптивной сеткой)
        pizza_frame = self.create_section(left_content, "🍅 ВЫБЕРИТЕ ВИД ПИЦЦЫ",
                                          bg_color="#FCE4EC")

        pizza_options = [
            ("Пепперони", "🍕", "#F8BBD0"),
            ("Маргарита", "🍅", "#F48FB1"),
            ("Вегетарианская", "🥦", "#EC407A"),
            ("Гавайская", "🍍", "#AD1457"),
            ("Четыре сыра", "🧀", "#880E4F"),
            ("Барбекю", "🥩", "#F06292")
        ]

        pizza_container = tk.Frame(pizza_frame, bg="#FCE4EC")
        pizza_container.pack(fill=tk.BOTH, expand=True, pady=10)

        # Используем grid для сетки
        self.pizza_grid_frame = tk.Frame(pizza_container, bg="#FCE4EC")
        self.pizza_grid_frame.pack(fill=tk.BOTH, expand=True)

        self.create_pizza_tiles_grid(pizza_options)

        # 4. Количество и стратегия ценообразования
        strategy_frame = tk.Frame(left_content, bg="white")
        strategy_frame.pack(fill=tk.X, pady=(20, 0))

        # Паттерн Стратегия
        strategy_label = tk.Label(strategy_frame, text="🎯 ПАТТЕРН СТРАТЕГИЯ",
                                  font=("Arial", 14, "bold"), bg="white", fg="#2196F3")
        strategy_label.pack(anchor="w", pady=(0, 10))

        strategy_container = tk.Frame(strategy_frame, bg="#E3F2FD", padx=15, pady=15)
        strategy_container.pack(fill=tk.X)

        tk.Label(strategy_container, text="Выберите стратегию ценообразования:",
                 font=("Arial", 11), bg="#E3F2FD").pack(anchor="w")

        # Радиокнопки для выбора стратегии
        strategies_frame = tk.Frame(strategy_container, bg="#E3F2FD")
        strategies_frame.pack(fill=tk.X, pady=10)

        strategies = [
            ("standard", "📊 Стандартная цена", "Обычная цена без скидок"),
            ("bulk", "💰 Оптовая скидка", "Скидка 10% при заказе от 3 пицц"),
            ("happy", "🎉 Счастливые часы", "Скидка 20% с 14:00 до 16:00")
        ]

        for value, text, desc in strategies:
            frame = tk.Frame(strategies_frame, bg="#E3F2FD")
            frame.pack(fill=tk.X, pady=2)

            rb = tk.Radiobutton(frame, text=text, variable=self.pricing_strategy_var,
                                value=value, command=self.update_order_summary,
                                bg="#E3F2FD", font=("Arial", 10))
            rb.pack(side=tk.LEFT)

            tk.Label(frame, text=desc, font=("Arial", 8),
                     bg="#E3F2FD", fg="#666").pack(side=tk.LEFT, padx=(10, 0))

        # Количество пицц
        qty_frame = tk.Frame(strategy_container, bg="#E3F2FD")
        qty_frame.pack(fill=tk.X, pady=(10, 0))

        tk.Label(qty_frame, text="Количество пицц:",
                 font=("Arial", 11), bg="#E3F2FD").pack(side=tk.LEFT)

        spin_frame = tk.Frame(qty_frame, bg="#E3F2FD")
        spin_frame.pack(side=tk.RIGHT)

        dec_btn = tk.Button(spin_frame, text="-",
                            font=("Arial", 12, "bold"),
                            command=self.decrement_qty,
                            bg="#FF7043", fg="white",
                            cursor="hand2", width=2)
        dec_btn.pack(side=tk.LEFT, padx=2)

        self.qty_display = tk.Label(spin_frame, text="1",
                                    font=("Arial", 16, "bold"),
                                    bg="white", width=3,
                                    relief=tk.SUNKEN)
        self.qty_display.pack(side=tk.LEFT, padx=2)

        inc_btn = tk.Button(spin_frame, text="+",
                            font=("Arial", 12, "bold"),
                            command=self.increment_qty,
                            bg="#4CAF50", fg="white",
                            cursor="hand2", width=2)
        inc_btn.pack(side=tk.LEFT, padx=2)

        # ===== СРЕДНЯЯ КОЛОНКА - КОРЗИНА (КОМПОНОВЩИК + ДЕКОРАТОР) =====

        middle_content = tk.Frame(middle_column, bg="white",
                                  relief=tk.RAISED, borderwidth=2,
                                  padx=15, pady=15)
        middle_content.pack(fill=tk.BOTH, expand=True)

        # Паттерн Компоновщик и Декоратор
        composite_label = tk.Label(middle_content, text="🎨 ПАТТЕРНЫ КОМПОНОВЩИК & ДЕКОРАТОР",
                                   font=("Arial", 14, "bold"), bg="white", fg="#2196F3")
        composite_label.pack(anchor="w", pady=(0, 15))

        # Детали заказа (предпросмотр)
        summary_container = tk.Frame(middle_content, bg="#F5F5F5",
                                     relief=tk.SUNKEN, borderwidth=1)
        summary_container.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        self.summary_text = tk.Text(summary_container,
                                    font=("Arial", 10),
                                    bg="white", relief=tk.FLAT,
                                    wrap=tk.WORD, height=10)
        self.summary_text.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)

        # Список текущего заказа
        order_list_frame = tk.Frame(middle_content, bg="#E8F5E9", padx=10, pady=10)
        order_list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        tk.Label(order_list_frame, text="🛒 ТЕКУЩИЙ ЗАКАЗ:",
                 font=("Arial", 11, "bold"), bg="#E8F5E9").pack(anchor="w", pady=(0, 5))

        # Контейнер для списка заказов
        order_list_container = tk.Frame(order_list_frame, bg="white",
                                        relief=tk.SUNKEN, borderwidth=1)
        order_list_container.pack(fill=tk.BOTH, expand=True)

        # Виджет для отображения списка заказа
        self.order_text_widget = tk.Text(order_list_container,
                                         font=("Arial", 10),
                                         bg="white", relief=tk.FLAT,
                                         wrap=tk.WORD, height=8)
        self.order_text_widget.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)
        self.order_text_widget.config(state=tk.DISABLED)

        # Кнопка очистки заказа
        clear_order_btn = tk.Button(order_list_frame, text="🗑️ Очистить заказ",
                                    command=self.clear_current_order,
                                    font=("Arial", 9),
                                    bg="#FF9800", fg="white",
                                    cursor="hand2")
        clear_order_btn.pack(anchor="e", pady=(5, 0))

        # Декораторы
        decorator_frame = tk.Frame(middle_content, bg="#FFF8E1", padx=10, pady=10)
        decorator_frame.pack(fill=tk.X, pady=(0, 15))

        tk.Label(decorator_frame, text="✨ ДОПОЛНИТЕЛЬНЫЕ ОПЦИИ (ДЕКОРАТОРЫ):",
                 font=("Arial", 10, "bold"), bg="#FFF8E1").pack(anchor="w")

        decorators_frame = tk.Frame(decorator_frame, bg="#FFF8E1")
        decorators_frame.pack(fill=tk.X, pady=5)

        self.urgent_var = tk.BooleanVar(value=False)
        self.gift_var = tk.BooleanVar(value=False)

        tk.Checkbutton(decorators_frame, text="⚡ Срочный заказ (+100 руб)",
                       variable=self.urgent_var, command=self.update_order_summary,
                       bg="#FFF8E1", font=("Arial", 9)).pack(anchor="w", pady=2)

        tk.Checkbutton(decorators_frame, text="🎁 Бесплатный соус в подарок",
                       variable=self.gift_var, command=self.update_order_summary,
                       bg="#FFF8E1", font=("Arial", 9)).pack(anchor="w", pady=2)

        # Итоговая цена
        price_frame = tk.Frame(middle_content, bg="#4CAF50",
                               padx=15, pady=12)
        price_frame.pack(fill=tk.X)

        self.total_price_label = tk.Label(price_frame, text="0 руб.",
                                          font=("Arial", 22, "bold"),
                                          bg="#4CAF50", fg="white")
        self.total_price_label.pack()

        tk.Label(price_frame, text="ОБЩАЯ СТОИМОСТЬ",
                 font=("Arial", 9), bg="#4CAF50", fg="#E8F5E9").pack()

        # Кнопки заказа
        button_frame = tk.Frame(middle_content, bg="white")
        button_frame.pack(fill=tk.X, pady=15)

        tk.Button(button_frame, text="🛒 ДОБАВИТЬ В ЗАКАЗ",
                  command=self.add_to_order,
                  font=("Arial", 11, "bold"),
                  bg="#FF9800", fg="white",
                  padx=15, pady=8, cursor="hand2").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))

        tk.Button(button_frame, text="🚀 ОФОРМИТЬ ЗАКАЗ",
                  command=self.confirm_order,
                  font=("Arial", 11, "bold"),
                  bg="#F44336", fg="white",
                  padx=15, pady=8, cursor="hand2").pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))

        # ===== ПРАВАЯ КОЛОНКА - ЛОГИ (НАБЛЮДАТЕЛЬ + СОСТОЯНИЕ) =====

        right_content = tk.Frame(right_column, bg="white",
                                 relief=tk.RAISED, borderwidth=2,
                                 padx=15, pady=15)
        right_content.pack(fill=tk.BOTH, expand=True)

        # Паттерн Наблюдатель
        observer_label = tk.Label(right_content, text="👀 ПАТТЕРН НАБЛЮДАТЕЛЬ",
                                  font=("Arial", 14, "bold"), bg="white", fg="#2196F3")
        observer_label.pack(anchor="w", pady=(0, 10))

        # Логи событий
        log_container = tk.Frame(right_content, bg="#F5F5F5",
                                 relief=tk.SUNKEN, borderwidth=1)
        log_container.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        self.log_text = tk.Text(log_container,
                                font=("Arial", 9),
                                bg="white", relief=tk.FLAT,
                                wrap=tk.WORD, height=15)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)

        # Кнопка очистки логов
        tk.Button(right_content, text="🗑️ ОЧИСТИТЬ ЛОГИ",
                  command=self.clear_logs,
                  font=("Arial", 10),
                  bg="#9E9E9E", fg="white",
                  padx=10, pady=5, cursor="hand2").pack(fill=tk.X, pady=(5, 0))

        # Паттерн Состояние
        state_label = tk.Label(right_content, text="🔄 ПАТТЕРН СОСТОЯНИЕ",
                               font=("Arial", 14, "bold"), bg="white", fg="#2196F3")
        state_label.pack(anchor="w", pady=(10, 5))

        state_frame = tk.Frame(right_content, bg="#E8EAF6", padx=10, pady=10)
        state_frame.pack(fill=tk.X, pady=(0, 10))

        self.state_label = tk.Label(state_frame, text="🆕 Новый заказ",
                                    font=("Arial", 12, "bold"), bg="#E8EAF6", fg="#2196F3")
        self.state_label.pack()

        tk.Label(state_frame, text="Статус заказа:",
                 font=("Arial", 9), bg="#E8EAF6").pack(anchor="w", pady=(5, 0))

        # Информация о паттернах
        info_frame = tk.Frame(right_content, bg="#E8EAF6", padx=10, pady=10)
        info_frame.pack(fill=tk.X, pady=(10, 0))

        tk.Label(info_frame, text="ℹ️ ИСПОЛЬЗУЕМЫЕ ПАТТЕРНЫ:",
                 font=("Arial", 10, "bold"), bg="#E8EAF6").pack(anchor="w")

        patterns = [
            "🏭 Фабрика - создание компонентов",
            "🎨 Компоновщик - структура заказа",
            "👀 Наблюдатель - логирование событий",
            "✨ Декоратор - доп. опции",
            "🎯 Стратегия - ценообразование",
            "🔄 Состояние - статус заказа"
        ]

        for pattern in patterns:
            tk.Label(info_frame, text=f"• {pattern}",
                     font=("Arial", 8), bg="#E8EAF6", fg="#666").pack(anchor="w")

        # Теперь устанавливаем начальные значения и обновляем
        self.select_size("Средняя")
        self.select_crust("Тонкая")
        self.select_pizza("Пепперони")
        self.update_order_summary()
        self.update_order_list()
        self.update_total_price()

        # Обновляем ширину canvas
        self.root.after(100, self.update_canvas_width)

        # Биндим изменение размера окна с защитой от рекурсии
        self.root.bind("<Configure>", self.schedule_resize)

    def schedule_resize(self, event=None):
        """Запланировать обновление размера с задержкой"""
        if event and event.widget == self.root:
            if self.resize_timer:
                self.root.after_cancel(self.resize_timer)

            self.resize_timer = self.root.after(250, self.on_window_resize)

    def create_pizza_tiles_grid(self, pizza_options):
        """Создать сетку плиток с учетом текущего размера окна"""
        # Очищаем старую сетку
        for widget in self.pizza_grid_frame.winfo_children():
            widget.destroy()

        # Определяем количество колонок
        window_width = self.root.winfo_width()
        if window_width < 1000:
            columns = 2
        else:
            columns = 3

        # Создаем сетку
        for i, (text, emoji, color) in enumerate(pizza_options):
            row = i // columns
            col = i % columns

            self.pizza_grid_frame.grid_rowconfigure(row, weight=1, uniform="pizza_row")
            self.pizza_grid_frame.grid_columnconfigure(col, weight=1, uniform="pizza_col")

            tile_frame = tk.Frame(self.pizza_grid_frame, bg="#FCE4EC", padx=5, pady=5)
            tile_frame.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

            tile = TileButton(tile_frame, text,
                              command=lambda t=text: self.select_pizza(t),
                              emoji=emoji,
                              color=color,
                              selected_color="#C2185B",
                              selected_text_color="white",
                              width=110, height=110)
            tile.pack(fill=tk.BOTH, expand=True)

            pizza_component = self.factory.create_pizza_type(text)
            tk.Label(tile_frame, text=pizza_component.get_description(),
                     font=("Arial", 8), bg="#FCE4EC", fg="#666",
                     wraplength=100).pack(pady=(5, 0))

            self.pizza_tiles[text] = tile

    def update_canvas_width(self):
        """Обновить ширину canvas"""
        if hasattr(self, 'canvas'):
            self.canvas.itemconfig(self.canvas_frame, width=self.canvas.winfo_width())

    def _on_mousewheel(self, event):
        """Обработка прокрутки колесиком мыши"""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def on_window_resize(self, event=None):
        """Обработчик изменения размера окна с защитой от рекурсии"""
        if self.resize_scheduled:
            return

        self.resize_scheduled = True

        try:
            if hasattr(self, 'canvas') and self.canvas:
                # Обновляем ширину canvas
                self.canvas.itemconfig(self.canvas_frame, width=self.canvas.winfo_width())

            # Пересчитываем компоновку
            self.root.update_idletasks()

        finally:
            self.resize_scheduled = False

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

    def select_size(self, size):
        self.selected_size.set(size)
        for name, tile in self.size_tiles.items():
            if name == size:
                tile.select()
            else:
                tile.deselect()
        self.update_order_summary()
        self.order_subject.notify("Выбран размер", size)

    def select_crust(self, crust):
        self.selected_crust.set(crust)
        for name, tile in self.crust_tiles.items():
            if name == crust:
                tile.select()
            else:
                tile.deselect()
        self.update_order_summary()
        self.order_subject.notify("Выбран тип корки", crust)

    def select_pizza(self, pizza):
        self.selected_pizza.set(pizza)
        for name, tile in self.pizza_tiles.items():
            if name == pizza:
                tile.select()
            else:
                tile.deselect()
        self.update_order_summary()
        self.order_subject.notify("Выбран тип пиццы", pizza)

    def increment_qty(self):
        current = int(self.qty_display.cget("text"))
        if current < 10:
            current += 1
            self.qty_display.config(text=str(current))
            self.quantity_var.set(current)
            self.update_order_summary()
            self.order_subject.notify("Увеличено количество", current)

    def decrement_qty(self):
        current = int(self.qty_display.cget("text"))
        if current > 1:
            current -= 1
            self.qty_display.config(text=str(current))
            self.quantity_var.set(current)
            self.update_order_summary()
            self.order_subject.notify("Уменьшено количество", current)

    def update_order_summary(self):
        if not hasattr(self, 'summary_text') or self.summary_text is None:
            return

        # Создаем новую пиццу для предпросмотра
        self.current_pizza = PizzaComposite()
        self.current_pizza.quantity = self.quantity_var.get()

        # Добавляем компоненты с помощью Фабрики
        self.current_pizza.add_component(
            self.factory.create_size(self.selected_size.get())
        )
        self.current_pizza.add_component(
            self.factory.create_crust(self.selected_crust.get())
        )
        self.current_pizza.add_component(
            self.factory.create_pizza_type(self.selected_pizza.get())
        )

        # Создаем временный заказ для предпросмотра
        temp_order = OrderComposite()
        temp_order.add_item(self.current_pizza)

        # Применяем декораторы
        decorated_temp = temp_order
        if self.urgent_var.get():
            decorated_temp = UrgentOrderDecorator(decorated_temp, urgent_fee=100)
        if self.gift_var.get():
            decorated_temp = GiftDecorator(decorated_temp, gift="Соус бесплатно")

        # Обновляем текстовое поле
        self.summary_text.config(state=tk.NORMAL)
        self.summary_text.delete(1.0, tk.END)

        description = decorated_temp.accept(self.description_visitor)
        self.summary_text.insert(tk.END, f"ПРЕДПРОСМОТР:\n\n{description}")
        self.summary_text.config(state=tk.DISABLED)

        # Обновляем логи
        self.update_logs()

    def update_order_list(self):
        """Обновить список заказа"""
        if not hasattr(self, 'order_text_widget') or self.order_text_widget is None:
            return

        self.order_text_widget.config(state=tk.NORMAL)
        self.order_text_widget.delete(1.0, tk.END)

        items = self.current_order.get_items()
        if not items:
            self.order_text_widget.insert(tk.END, "Заказ пуст\nДобавьте пиццу в заказ!")
        else:
            total_pizzas = 0
            for i, item in enumerate(items, 1):
                # Получаем описание через Посетитель
                if isinstance(item, OrderDecorator):
                    # Для декорированных заказов
                    price = item.get_price()
                    description = item.get_description()
                    self.order_text_widget.insert(tk.END,
                                                  f"{i}. Декорированный заказ\n"
                                                  f"   Цена: {price} руб.\n"
                                                  f"   {description}\n\n")
                elif isinstance(item, OrderComposite):
                    # Для обычных заказов
                    for sub_item in item.get_items():
                        if isinstance(sub_item, PizzaComposite):
                            pizza_type = sub_item.get_pizza_type()
                            size = sub_item.get_size()
                            crust = sub_item.get_crust()
                            if pizza_type and size:
                                pizza_info = f"{pizza_type.get_name()}"
                                size_info = f"{size.get_name()}"
                                crust_info = f"{crust.get_name()}" if crust else ""
                                total_pizzas += sub_item.quantity

                                self.order_text_widget.insert(tk.END,
                                                              f"{i}. {pizza_info}\n"
                                                              f"   Размер: {size_info}\n"
                                                              f"   Корка: {crust_info}\n"
                                                              f"   Количество: {sub_item.quantity} шт.\n"
                                                              f"   Цена: {item.get_price()} руб.\n\n")
                                break
                else:
                    self.order_text_widget.insert(tk.END, f"{i}. Неизвестный элемент\n")

        # Обновляем статус состояния
        self.update_order_state()

        self.order_text_widget.config(state=tk.DISABLED)

    def update_total_price(self):
        """Обновить общую стоимость заказа"""
        if not hasattr(self, 'total_price_label') or self.total_price_label is None:
            return

        total_price = self.current_order.get_price()
        self.total_price_label.config(text=f"{total_price} руб.")
        self.order_subject.notify("Общая стоимость обновлена", f"{total_price} руб.")

    def update_order_state(self):
        """Обновить статус заказа"""
        if hasattr(self, 'state_label'):
            items_count = len(self.current_order.get_items())
            if items_count == 0:
                self.order_state_context.set_state(NewOrderState())
            elif items_count == 1:
                self.order_state_context.set_state(ProcessingState())
            else:
                self.order_state_context.set_state(CookingState())

            self.state_label.config(text=self.order_state_context.get_status())

    def update_logs(self):
        """Обновить окно логов (паттерн Наблюдатель)"""
        if self.log_text:
            self.log_text.config(state=tk.NORMAL)
            self.log_text.delete(1.0, tk.END)

            logs = self.status_observer.get_logs()
            if logs:
                for log in logs[-15:]:  # Показываем последние 15 записей
                    self.log_text.insert(tk.END, f"{log}\n")
            else:
                self.log_text.insert(tk.END, "Логи событий будут отображаться здесь...\n")

            self.log_text.see(tk.END)
            self.log_text.config(state=tk.DISABLED)

    def clear_logs(self):
        """Очистить логи"""
        self.status_observer.logs.clear()
        self.update_logs()
        self.order_subject.notify("Логи очищены")

    def clear_current_order(self):
        """Очистить текущий заказ"""
        if not self.current_order.get_items():
            messagebox.showinfo("Заказ пуст", "Заказ уже пуст!")
            return

        confirm = messagebox.askyesno("Очистка заказа",
                                      "Вы уверены, что хотите очистить весь заказ?")
        if confirm:
            self.current_order = OrderComposite()
            self.update_order_list()
            self.update_total_price()
            self.order_subject.notify("Заказ очищен")
            self.update_logs()

    def add_to_order(self):
        """Добавить текущую пиццу в заказ"""
        if self.current_pizza is None:
            messagebox.showwarning("Ошибка", "Сначала создайте пиццу!")
            return

        try:
            # Создаем копию текущей пиццы
            pizza_to_add = PizzaComposite()
            pizza_to_add.quantity = self.quantity_var.get()

            # Копируем компоненты
            for component in self.current_pizza.components:
                pizza_to_add.add_component(component)

            # Создаем заказ для этой пиццы
            pizza_order = OrderComposite()
            pizza_order.add_item(pizza_to_add)

            # Применяем декораторы
            decorated_pizza = pizza_order
            if self.urgent_var.get():
                decorated_pizza = UrgentOrderDecorator(decorated_pizza, urgent_fee=100)
            if self.gift_var.get():
                decorated_pizza = GiftDecorator(decorated_pizza, gift="Соус бесплатно")

            # Добавляем в общий заказ
            self.current_order.add_item(decorated_pizza)

            # Уведомляем наблюдателей
            pizza_type = pizza_to_add.get_pizza_type()
            if pizza_type:
                self.order_subject.notify("Пицца добавлена в заказ",
                                          f"{pizza_type.get_name()} x{pizza_to_add.quantity}")

            # Обновляем отображение
            self.update_order_list()
            self.update_total_price()
            self.update_logs()

            # Сбрасываем флаги декораторов
            self.urgent_var.set(False)
            self.gift_var.set(False)
            self.update_order_summary()

            messagebox.showinfo("Добавлено",
                                f"Пицца добавлена в заказ!\n"
                                f"Текущее количество позиций: {len(self.current_order.get_items())}\n"
                                f"Общая стоимость: {self.current_order.get_price()} руб.")

        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось добавить пиццу: {str(e)}")

    def confirm_order(self):
        """Оформить заказ"""
        if not self.current_order.get_items():
            messagebox.showwarning("Пустой заказ", "Добавьте хотя бы одну пиццу в заказ!")
            return

        # Генерируем описание заказа с помощью Посетителя
        order_description = self.current_order.accept(self.description_visitor)
        total_price = self.current_order.accept(self.price_visitor)

        confirm_text = (
            f"📋 ПОДТВЕРЖДЕНИЕ ЗАКАЗА\n\n"
            f"{order_description}\n\n"
            f"Подтвердить оформление заказа?"
        )

        confirm = messagebox.askyesno("Подтверждение заказа", confirm_text)

        if confirm:
            self.order_state_context.set_state(ReadyState())
            self.order_subject.notify("Заказ оформлен", f"#{self.current_order.order_id}")
            self.show_cooking_screen(self.current_order)

    def show_cooking_screen(self, order):
        """Показать экран приготовления"""
        # Очищаем окно
        for widget in self.root.winfo_children():
            widget.destroy()

        # Устанавливаем время приготовления
        self.total_cooking_time = order.cooking_time
        self.elapsed_time = 0
        self.timer_running = True

        # Адаптивный контейнер для экрана приготовления
        cooking_container = tk.Frame(self.root, bg="#2C3E50")
        cooking_container.pack(fill=tk.BOTH, expand=True)

        # Заголовок
        header = tk.Frame(cooking_container, bg="#34495E", height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        tk.Label(header, text="🍳 ПРИГОТОВЛЕНИЕ ПИЦЦЫ",
                 font=("Arial", 20, "bold"), bg="#34495E", fg="white").pack(expand=True)

        # Основной контент
        content = tk.Frame(cooking_container, bg="#2C3E50", padx=20, pady=20)
        content.pack(fill=tk.BOTH, expand=True)

        # Вертикальная компоновка
        anim_frame = tk.Frame(content, bg="#2C3E50")
        anim_frame.pack(fill=tk.X, pady=(0, 20))

        self.pizza_emoji = tk.Label(anim_frame, text="🍕",
                                    font=("Arial", 80), bg="#2C3E50", fg="white")
        self.pizza_emoji.pack()

        self.status_label = tk.Label(anim_frame,
                                     text="Подготовка ингредиентов...",
                                     font=("Arial", 16),
                                     bg="#2C3E50", fg="#ECF0F1")
        self.status_label.pack(pady=(10, 0))

        # Прогресс
        progress_frame = tk.Frame(content, bg="#2C3E50")
        progress_frame.pack(fill=tk.BOTH, expand=True)

        # Информация о заказе
        info_frame = tk.Frame(progress_frame, bg="#34495E", padx=15, pady=15)
        info_frame.pack(fill=tk.X, pady=(0, 15))

        tk.Label(info_frame, text="📋 ДЕТАЛИ ЗАКАЗА",
                 font=("Arial", 14, "bold"), bg="#34495E", fg="white").pack(anchor=tk.W)

        order_description = order.accept(self.description_visitor)
        tk.Label(info_frame, text=order_description, font=("Arial", 10),
                 bg="#34495E", fg="#BDC3C7", justify=tk.LEFT).pack(anchor=tk.W, pady=(8, 0))

        # Прогресс-бар
        progress_bar_frame = tk.Frame(progress_frame, bg="#2C3E50")
        progress_bar_frame.pack(fill=tk.X, pady=10)

        tk.Label(progress_bar_frame, text="ПРОГРЕСС",
                 font=("Arial", 12, "bold"), bg="#2C3E50", fg="#ECF0F1").pack(anchor=tk.W)

        self.progress_bar = ttk.Progressbar(progress_bar_frame, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=10)

        # Таймер
        timer_frame = tk.Frame(progress_frame, bg="#2C3E50")
        timer_frame.pack(fill=tk.X, pady=10)

        self.timer_display = tk.Label(timer_frame,
                                      text=f"0:{self.total_cooking_time:02d}",
                                      font=("Arial", 24, "bold"),
                                      bg="#2C3E50", fg="#3498DB")
        self.timer_display.pack()

        tk.Label(timer_frame, text="Осталось времени",
                 font=("Arial", 10), bg="#2C3E50", fg="#95A5A6").pack()

        # Кнопка нового заказа
        self.next_btn = tk.Button(progress_frame,
                                  text="✨ НОВЫЙ ЗАКАЗ",
                                  command=self.reset_order,
                                  font=("Arial", 12, "bold"),
                                  bg="#E74C3C", fg="white",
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
            self.timer_display.config(text="ГОТОВО!", fg="#2ECC71")
            self.progress_bar['value'] = 100

            # Обновляем состояние
            self.order_state_context.set_state(DeliveredState())

            # Показываем сообщение
            messagebox.showinfo("Готово!",
                                f"🎉 Ваша пицца приготовлена!\n"
                                f"Время приготовления: {self.total_cooking_time} секунд\n"
                                f"Приятного аппетита!")

            # Активируем кнопку
            self.next_btn.config(state=tk.NORMAL, bg="#27AE60")
            self.timer_running = False

    def reset_order(self):
        """Сбросить заказ и начать заново"""
        self.timer_running = False
        self.current_order = OrderComposite()
        self.current_pizza = None
        self.decorated_order = None

        # Создаем новый интерфейс
        self.create_widgets()


if __name__ == "__main__":
    root = tk.Tk()

    # Настройка стилей
    style = ttk.Style()
    style.theme_use('clam')

    # Стиль для прогресс-бара
    style.configure("TProgressbar",
                    background='#3498DB',
                    troughcolor='#34495E',
                    bordercolor='#34495E',
                    lightcolor='#3498DB',
                    darkcolor='#3498DB')

    app = PizzaOrderApp(root)

    # Центрирование окна
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')

    # Делаем окно адаптивным
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)

    root.mainloop()