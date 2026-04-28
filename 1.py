class Restaurant():

    def __init__(self, restaurant_name = "Ноунейм какой-то", cuisine_type = "Всемирное", start_raiting = 5, cleaner = None):
        self.name = restaurant_name
        self.cuisine = cuisine_type
        self.raiting = start_raiting
        self.cleaner = cleaner

    def describe_restaurant(self):
        print(f"Название: {self.name}")
        print(f"Кухня: {self.cuisine}")
        print()

    def open_restaurant(self):
        print(f"Ресторан {self.name} открыт")
        print()

    def setRaiting(self, newRaiting):
        self.raiting = newRaiting

    def clean(self):
        if self.cleaner:
            self.cleaner.clean()
        else:
            print("У вас нет уборщиков, поэтому вы чистите ресторан своими руками :(")

class Cleaner():

    def __init__(self, startName):
        self.name = startName

    def clean(self):
        print(f"Теперь {self.name} работает :(")

class IceCreamStand(Restaurant):

    def __init__(self, restaurant_name = "Ноунейм какой-то", cuisine_type = "Всемирное", start_raiting = 5, cleaner = None, flavors = [], location = "Там", time_period = "Работать!"):
        super().__init__(restaurant_name, cuisine_type, start_raiting, cleaner)
        self.flavors = flavors
        self.location = location
        self.time_period = time_period

    def get_flavors(self):
        if self.flavors == []:
            print("Мороженого нема")
        for i in self.flavors:
            print(i, end = " ")

    def add_flavors(self, flavor):
        self.flavors.append(flavor)

    def remove_flavors(self, flavor):
        self.flavors.remove(flavor)

    def check_flavors(self, flavor):
        if flavor in self.flavors:
            print("В наличии")
        else:
            print("Не в наличии")

    def ice_stick(self, flavor):
        print(f"{flavor} мороженое на палочке готово")

    def ice_cone(self, flavor):
        print(f"{flavor} мороженное в рожке готово")

IceCreamStand1 = IceCreamStand("Олух", flavors = ["Клубничное", "Шоколадное", "Банановое"])
IceCreamStand1.get_flavors()

