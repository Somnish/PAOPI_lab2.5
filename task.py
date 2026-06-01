import uuid
from dataclasses import dataclass
from enum import Enum
from typing import List

# 1. Перелічуваний тип
class ListingType(Enum):
    RENT = "Оренда"
    SALE = "Продаж"


# 2. Структура даних
@dataclass
class Client:
    name: str
    phone: str
    email: str


# 3. Базовий клас
class Property:
    def __init__(self, title: str, price: float, area: float, client: Client, listing_type: ListingType):
        self._id = str(uuid.uuid4())[:8]  # Залишено генерацію ID
        self.title = title
        self.price = price
        self.area = area
        self.client = client
        self.listing_type = listing_type

    def __str__(self) -> str:
        return f"[{self._id}] {self.title} | {self.listing_type.value} | Ціна: {self.price:,.0f} грн"


# 4. Класи нащадки (Наслідування та Поліморфізм)
class Apartment(Property):
    def __init__(self, title: str, price: float, area: float, client: Client, listing_type: ListingType, floor: int):
        super().__init__(title, price, area, client, listing_type)
        self.floor = floor

def __str__(self) -> str:
        return f"[{self._id}] {self.title} | Квартира (Поверх: {self.floor}) | {self.listing_type.value} | Ціна: {self.price:,.0f} грн"


class CommercialSpace(Property):
    def __init__(self, title: str, price: float, area: float, client: Client, listing_type: ListingType, business_type: str):
        super().__init__(title, price, area, client, listing_type)
        self.business_type = business_type

def __str__(self) -> str:
        return f"[{self._id}] {self.title} | Комерція ({self.business_type}) | {self.listing_type.value} | Ціна: {self.price:,.0f} грн"


class House(Property):
    def __init__(self, title: str, price: float, area: float, client: Client, listing_type: ListingType, floors: int):
        super().__init__(title, price, area, client, listing_type)
        self.floors = floors

    def __str__(self) -> str:
        return f"[{self._id}] {self.title} | Будинок (Поверхів: {self.floors}) | {self.listing_type.value} | Ціна: {self.price:,.0f} грн"



# 5. Функтор (Збереження внутрішнього стану)
class CommissionCalculator:
    def __init__(self, sale_rate: float = 0.05, rent_rate: float = 0.5):
        self.sale_rate = sale_rate  # 5% від продажу
        self.rent_rate = rent_rate  # 50% від оренди
        self.calculations_count = 0  
        self.total_commission = 0.0  

    # Перевантаження оператора виклику об'єкта як функції
    def __call__(self, property_obj: Property) -> float:
        self.calculations_count += 1
        
        if property_obj.listing_type == ListingType.SALE:
            commission = property_obj.price * self.sale_rate
        else:
            commission = property_obj.price * self.rent_rate
            
        self.total_commission += commission
        return commission


# 6. Ітератор (Фільтрація за ціною та типом)
class PropertyFilterIterator:
    def __init__(self, properties, min_price, max_price, target_type):
        self.properties = properties
        self.min_price = min_price
        self.max_price = max_price
        self.target_type = target_type
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.properties):
            p = self.properties[self.index]
            self.index += 1
            if self.min_price <= p.price <= self.max_price and p.listing_type == self.target_type:
                return p
        raise StopIteration


# 7. Клас-менеджер (Композиція)
class Agency:
    def __init__(self, name: str):
        self.name = name
        self._properties: List[Property] = []
        # Композиція: менеджер містить примірник функтора
        self.commission_calc = CommissionCalculator()

    def add_property(self, prop: Property):
        self._properties.append(prop)
        # Автоматичний підрахунок комісії при додаванні
        self.commission_calc(prop)

    # Виклик кастомного ітератора
    def get_filtered_properties(self, min_price: float, max_price: float, target_type: ListingType) -> PropertyFilterIterator:
        return PropertyFilterIterator(self._properties, min_price, max_price, target_type)

    # --- Генератори та ліниві обчислення ---
    def export_to_csv_generator(self):
        yield "ID,Title,Category,ListingType,Price,Area,ClientName"  # Генерація заголовка
        for p in self._properties:
            category = type(p).__name__
            # Генерація рядка даних для кожного об'єкта
            yield f"{p._id},{p.title},{category},{p.listing_type.name},{p.price},{p.area},{p.client.name}"


# 8. Блок демонстрації роботи
if __name__ == "__main__":
    client1 = Client("Олена", "+380501234567", "olena@mail.com")
    client2 = Client("Максим", "+380671234567", "max@mail.com")

    agency = Agency("Elite House")

    # Створення та додавання об'єктів різних типів
    agency.add_property(Apartment("Квартира на Хрещатику", 25000, 60.0, client1, ListingType.RENT, floor=5))
    agency.add_property(Apartment("Студія на Подолі", 18000, 45.0, client2, ListingType.RENT, floor=2))
    agency.add_property(CommercialSpace("Офіс БЦ Parus", 2000000, 150.0, client1, ListingType.SALE, business_type="Офіс"))
    agency.add_property(House("Котедж в Ірпені", 4500000, 200.0, client2, ListingType.SALE, floors=2))
    agency.add_property(Apartment("Квартира на Оболоні", 22000, 55.0, client1, ListingType.RENT, floor=9))

    print("\n--- Демонстрація функтора (Збереження внутрішнього стану) ---")
    print(f"Об'єктів проаналізовано: {agency.commission_calc.calculations_count}")
    print(f"Загальна очікувана комісія: {agency.commission_calc.total_commission:,.0f} грн")

    print("\n--- Демонстрація кастомного ітератора (Фільтрація об'єктів) ---")
    print("Фільтр: ОРЕНДА, ціна від 20,000 до 30,000 грн")
    iterator = agency.get_filtered_properties(min_price=20000, max_price=30000, target_type=ListingType.RENT)
    for prop in iterator:
        print(f"Знайдено: {prop}")

    print("\n--- Демонстрація генератора (Лінивий експорт у CSV) ---")
    csv_gen = agency.export_to_csv_generator()
    print(next(csv_gen))  # Виведе заголовок CSV
    print(next(csv_gen))  # Виведе перший рядок даних
    print(next(csv_gen))  # Виведе другий рядок даних
    print("... (наступні рядки генеруватимуться за запитом)")