#Навасардян Виолетта 25ИСиП9-1
#ЧАСТЬ 1. ЗАДАНИЯ С ПОДРОБНЫМ РАЗБОРОМ
#Задание 1. Класс «Студент»
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def introduce(self):
#         print(f"Привет! Меня зовут {self.name}, мне {self.age} лет.")
# #Создание объекта и вызов метода
# student1 = Student("Анна", 18)
# student1.introduce()

#Задание 2. Класс «Прямоугольник»
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

#     def perimeter(self):
#         return 2 * (self.width + self.height)
# #Создание объекта
# rect = Rectangle(5, 3)
# print(f"Площадь: {rect.area()}")
# print(f"Периметр: {rect.perimeter()}")

#Задание 3. Класс «Счётчик»
# class Counter:
#     def __init__(self):
#         self.count = 0

#     def increment(self):
#         self.count += 1

#     def reset(self):
#         self.count = 0

#     def show(self):
#         print(f"Текущее значение: {self.count}")
# #Проверка
# c = Counter()
# c.show()       # 0 - начальное значение
# c.increment()
# c.increment()
# c.increment()
# c.show()       # 3 - после трёх вызовов increment
# c.reset()
# c.show()       # 0 - после сброса

#ЧАСТЬ 2. МНОГОУРОВНЕВЫЕ ЗАДАНИЯ ДЛЯ САМОСТОЯТЕЛЬНОГО ВЫПОЛНЕНИЯ
#Уровень 1 (базовый). Класс «Книга»
# class Book:
#     def __init__(self, title, author, year):
#         self.title = title
#         self.author = author
#         self.year = year

#     def info(self):
#         print(f"Название: {self.title}, Автор: {self.author}, Год: {self.year}")

# book1 = Book("Война и мир", "Л.Н. Толстой", 1869)
# book1.info()

#Уровень 2 (средний). Класс «Банковский счёт»
# class BankAccount:
#     def __init__(self, owner):
#         self.owner = owner
#         self.balance = 0

#     def deposit(self, amount):
#         self.balance += amount

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#         else:
#             print("Недостаточно средств")

#     def show_balance(self):
#         print(f"Баланс: {self.balance}")

# account = BankAccount("Иван")
# account.deposit(500)
# account.show_balance()      # Баланс: 500

# account.withdraw(200)
# account.show_balance()      # Баланс: 300

# account.withdraw(1000)      # Недостаточно средств
# account.show_balance()      # Баланс: 300

#Уровень 3 (повышенный). Класс «Студент» с успеваемостью
# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.grades = []

#     def add_grade(self, grade):
#         self.grades.append(grade)

#     def average(self):
#         if not self.grades:
#             return 0
#         return sum(self.grades) / len(self.grades)

#     def best_grade(self):
#         if not self.grades:
#             return None
#         return max(self.grades)

# student = Student("Пётр")
# student.add_grade(5)
# student.add_grade(4)
# student.add_grade(3)
# print(f"Средний балл: {student.average()}")   # Средний балл: 4.0
# print(f"Лучшая оценка: {student.best_grade()}")  # Лучшая оценка: 5

#Контрольные вопросы:
#1 Что такое класс? Чем он отличается от объекта? Класс - это шаблон (чертёж), описывающий, какие атрибуты и методы будут у объектов. Объект - конкретный экземпляр класса с собственными значениями атрибутов. Класс один, объектов по нему можно создать сколько угодно.

#2 Для чего используется метод __init__? Это конструктор: он вызывается автоматически при создании объекта и задаёт начальные значения его атрибутов.

#3 Что такое self? Ссылка на конкретный объект, для которого вызван метод. Через self метод обращается к атрибутам и другим методам этого объекта.

#4 Как создать объект класса? Вызвать класс как функцию с аргументами: student1 = Student("Анна", 18).

#5 Чем атрибут отличается от метода? Атрибут - это данные, хранящиеся в объекте (переменная), метод - функция, определённая внутри класса, то есть действие, которое объект может выполнять.

#6 Как обозначается «приватный» атрибут и зачем name mangling? Двумя подчёркиваниями: __name. Python искажает такое имя (name mangling), чтобы затруднить случайный доступ к внутренним данным класса извне. Одно подчёркивание _name - соглашение о «защищённом» атрибуте, без запрета доступа.

#7 Что такое наследование? Механизм, при котором дочерний класс получает все атрибуты и методы родительского и может добавлять свои или переопределять существующие. Пример из методички: class Puppy(Dog) - щенок наследует метод bark() и добавляет свой play().

#8 Может ли один класс иметь несколько объектов? Да. Общее у них - структура (одинаковый набор атрибутов и методов), различия - значения атрибутов у каждого свои.

#9 Как метод может изменить значение атрибута? Через присваивание: self.count = self.count + 1 или self.balance += amount - как в методе increment из задания 3.

#10 Что произойдёт при обращении к self.name, если атрибут не задан в __init__? Python выбросит ошибку AttributeError: 'Student' object has no attribute 'name' - атрибут просто не существует у объекта до присваивания.