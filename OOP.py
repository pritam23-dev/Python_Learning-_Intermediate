# ধাপ ১: Class ও Object ⬇️⬇️⬇⬇


# Class = নকশা / ছাঁচ / টেমপ্লেট
# Object = সেই নকশা থেকে তৈরি আসল জিনিস (এটাকে instanceও বলা হয়)

# class Book:
#     pass
# book1 = Book()
# book2 = Book()
# print(type(book1))
# print(book1 is book2)


# ধাপ ২: __init__ ও self ⬇️⬇️⬇⬇

# class Student:
#     def __init__(self, name, roll):      # নতুন student বানানোর সময় এটা নিজে নিজে চলে
#         self.nam = name                 # এই student-এর name সেভ করলাম
#         self.rol = roll                 # এই student-এর roll সেভ করলাম
# s1 = Student("Pri", 101)       # __init__ চলল: self = s1, name = "Pri", roll = 101
# s2 = Student("Priyanka", 102)  # __init__ চলল: self = s2, name = "Priyanka", roll = 102
# print(s1.nam, s1.rol)                 # Pri 101
# print(s2.nam, s2.rol)                 # Priyanka 102
#
# ##
# class Teacher:
#     def __init__(self, name, subject):
#         self.nam = name
#         self.subj = subject
# t1 = Teacher("Asad Sir:", "Math")
# t2 = Teacher("Mitu Mem:", "English")
# print(t1.nam, t1.subj)
# print(t2.nam, t2.subj)



# ধাপ ৩: Inheritance (উত্তরাধিকার) ⬇️⬇️⬇⬇
# Inheritance 4 প্রকার = Single,  Hierarchical, Multilevel, Multiple 💫💫💫💫

# # 1.Single Inheritance (একটা parent, একটা child) 👀
#
# class Person:                                 # parent class
#     def __init__(self, name):
#         self.name = name
#
#     def introduce(self):             # method
#         return f"I'm {self.name}."
#
# class Student(Person):                         # Student, Person থেকে উত্তরাধিকার পেল
#     def __init__(self, name, roll):
#         super().__init__(name)                 # parent-এর __init__ দিয়ে name সেট করো
#         self.roll = roll                       # নিজের নতুন তথ্য
#
#     def study(self):                           # নিজের নতুন কাজ
#         return f"{self.name} is reading."
#
# s = Student("Priyanka", 11)
# print(s.introduce())
# print(s.study())
# print(s.roll)
# print(s.name)


# # 2.Hierarchical Inheritance (একজন parent, অনেক child) 👀
#
# class Animal:                                   # parent class
#     def __init__(self, name):
#         self.name = name
#
#     def eat(self):
#         return f"{self.name} খাচ্ছে"
#
# class Dog(Animal):                              # child 1
#     def bark(self):
#         return f"{self.name}: ঘেউ ঘেউ"
#
# class Cat(Animal):                              # child 2
#     def meow(self):
#         return f"{self.name}: মিউ মিউ"
#
# d = Dog("Tommy")
# c = Cat("Mini")
#
# print(d.eat())
# print(d.bark())
# print(c.eat())
# print(c.meow())



# # 3. Multilevel Inheritance (ধাপে ধাপে উত্তরাধিকার) 👀
# # Real-life: দাদা → বাবা → ছেলে। ছেলে দাদার কিছু জিনিস পায়, কিন্তু সেটা বাবার মাধ্যমে আসে।
#
# class Vehicle:                              # level 1
#     def __init__(self, brand):
#         self.brand = brand
#
#     def start(self):
#         return f"{self.brand} চালু হলো"
#
# class Car(Vehicle):                         # level 2
#     def drive(self):
#         return f"{self.brand} গাড়ি চলছে"
#
# class ElectricCar(Car):                     # level 3
#     def charge(self):
#         return f"{self.brand} চার্জ হচ্ছে"
#
# e = ElectricCar("BMW M5")
# print(e.brand)      # Vehicle থেকে
# print(e.start())    # Vehicle থেকে
# print(e.drive())    # Car থেকে
# print(e.charge())   # নিজের



# # ৩. Multiple Inheritance (একাধিক parent) 👀
# # Real-life: একটা smartphone-এ ফোন করার ক্ষমতা আছে (Phone থেকে)
# # এবং ছবি তোলার ক্ষমতা আছে (Camera থেকে)। অর্থাৎ একই জিনিস দুটো আলাদা উৎস থেকে গুণ পেয়েছে।
#
# class Phone:
#     def call(self):
#         return "ফোন কল করা যাচ্ছে"
#
# class Camera:
#     def photo(self):
#         return "ছবি তোলা যাচ্ছে"
#
# class Smartphone(Phone, Camera):       # দুটো parent
#     pass
#
# s = Smartphone()
# print(s.call())     # Phone থেকে
# print(s.photo())    # Camera থেকে


# # practice 📋
# # তোমার অনুশীলন: একটা Shape class বানাও (parent)।
# # তারপর Circle আর Square দুটো child বানাও (hierarchical)।
# # প্রতিটা থেকে একটা করে method রাখো যেমন area()।
#
# import math
#
# class Shape:                            # parent
#     def __init__(self, name):
#         self.name = name
#
#     def describe(self):
#         return f"এটা একটা {self.name}"
#
# class Circle(Shape):                    # child 1
#     def __init__(self, radius):
#         super().__init__("বৃত্ত 🟣")        # parent-এর __init__ দিয়ে name সেট
#         self.radius = radius
#
#     def area(self):
#         return math.pi * self.radius ** 2
#
# class Square(Shape):                    # child 2
#     def __init__(self, side):
#         super().__init__("বর্গ 🟪")
#         self.side = side
#
#     def area(self):
#         return self.side ** 2
#
# c = Circle(5)
# s = Square(4)
#
# print(c.describe(), round(c.area(), 2)) #round(c.area(), 2) মানে হলো
# print(s.describe(), s.area())           # ক্ষেত্রফলের সংখ্যাটাকে দশমিকের পরে ২ ঘরে গোল করে দেখাও।


# # ধাপ ৪: Encapsulation (আবরণ)   ⬇️⬇️⬇⬇
# # তথ্য (data) আর কাজ (method) একসাথে একটা class-এর ভেতরে রাখা হয়,
# # আর ভেতরের তথ্য বাইরে থেকে সরাসরি বদলানো আটকানো হয়।
#
# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner                    # ধাপ ৪: Encapsulation (আবরণ)
#         self.__balance = balance              # __ দিয়ে শুরু: private, বাইরে থেকে সরাসরি না
#
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"{amount} টাকা জমা হলো")
#         else:
#             print("ভুল পরিমাণ")
#
#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance  -= amount
#             print(f"{amount} টাকা তোলা হলো")
#         else:
#             print("পর্যাপ্ত টাকা নেই")
#
#     def get_balance(self):
#         return f"আপনার মোট ব্যালান্স {self.__balance} টাকা"                 # balance দেখার নির্ধারিত পথ
#
#
# acc = BankAccount("Priyanka", 1000)
# print(acc.get_balance())
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.get_balance())


# # practice💫
# class Student:
#     def __init__(self, name, mark):
#         self.name = name
#         self.__mark = mark
#
#     def add_mark(self, mark):
#         if 0 <= mark <= 100:
#             self.__mark += mark
#             print(f"{self.name} এর মার্ক {self.__mark}")
#         else:
#             print("ভুল মার্ক")
#
#     def get_marks(self):
#         return self.__mark
#
#
# s = Student("Pri", 20)
#
# s.add_mark(30)
# s.add_mark(150)
# print(s.get_marks())



# # ধাপ ৫: Polymorphism (বহুরূপতা)  ⬇️⬇️⬇⬇
#
# class Animal:                               # parent
#     def __init__(self, name):
#         self.name = name
#
#     def speak(self):                        # সাধারণ রূপ
#         return f"{self.name} শব্দ করছে"
#
# class Dog(Animal):
#     def speak(self):                        # parent-এর speak() নিজের মতো করে লিখলাম (override)
#         return f"{self.name}: ঘেউ ঘেউ"
#
# class Cow(Animal):
#     def speak(self):
#         return f"{self.name}: হাম্বা"
#
# class Cat(Animal):
#     def speak(self):
#         return f"{self.name}: মিউ মিউ"
#
# class Duck(Animal):
#     def speak(self):
#         return f"{self.name}: প্যাঁক প্যাঁক"
#
# animal = [Dog("Tommy"), Cow("Lal"), Cat("Mini"), Duck("Raja")]
# for a in animal:
#     print(a.name)
#     print(a.speak())                     # প্রতিবার speak() ভিন্ন কাজ করছে
#
#
# # একটা ফাংশনেও এটা কাজ করে:
# def make_sound(animal):
#     print(animal.speak())
#
# make_sound(Dog("Tommy"))
# make_sound(Duck("Raju"))


# # practice📋
#
# class Payment:                              # parent
#     def pay(self, amount):
#         print("পেমেন্ট করা হচ্ছে...")
#
# class Bekas(Payment):                       # child 1
#     def pay(self, amount):
#         print(f"bekas দিয়ে {amount} টাকা পাঠানো হলো")
#
# class Cash(Payment):                       # child 2
#     def pay(self, amount):
#         print(f"নগদে {amount} টাকা দেওয়া হলো")
#
# payment = [Bekas(), Cash()]
#
# for p in payment:
#     p.pay(900)



# # ধাপ ৬: Magic / Dunder Methods (__str__ ও __repr__)   ⬇️⬇️⬇⬇
#
# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
#
#     def __str__(self):
#         return f"'{self.title}' - {self.author}"
#
#     def __repr__(self):
#         return f"Book (title={self.title!r}, author={self.author!r})"
#
# b = Book("পথের পাঁচালী", "বিভূতিভূষণ")
# print(b)
# print(repr(b))
# # !r মানে হলো ভেতরের মানকে repr আকারে দেখাও, অর্থাৎ স্ট্রিং হলে তার চারপাশে quote সহ।
# # এটা __repr__-এর ভেতরে খুব কাজে লাগে।


# # practice 📋
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def __str__(self):
#         return f"{self.name} - {self.price} টাকা"
#
#     def __repr__(self):
#         return f"Product(name={self.name!r}, price={self.price!r})"
#
# p = Product("কলম",10)
# print(p)
# print(repr(p))



# ধাপ ৭: @classmethod, @staticmethod ও @property , এই তিনটা হলো decorator ⬇️⬇️⬇⬇

# # 1. @property: method-কে attribute এর মতো ব্যবহার করা। 💫
# # তিনটা অংশ: getter, setter, deleter
# class Person:
#     def __init__(self, name, age):
#         self.name= name
#         self.age = age              # এখানে setter চলবে (নিচে দেখো)
#
#     @property                       # Getter (মান পড়া)
#     def age(self):
#         return self._age
#
#     @age.setter                     # setter: মান লেখার সময় নিয়ম
#     def age(self, value):
#         if value < 0:
#             raise ValueError("বয়স ঋণাত্মক হতে পারে না")
#         self._age = value
#
# p = Person("Priyanka", 18)
# print(p.age)        # 20          (() ছাড়া, method চলল)
#
# p.age = 25          # setter চলল, নিয়ম পাস
# print(p.age)        # 25
# p.age = -5          # ValueError: বয়স ঋণাত্মক হতে পারে না


# # 2. @classmethod: class-এর সঙ্গে কাজ করা, object-এর সঙ্গে নয়।  💫
# class Date:
#     def __init__(self, day, month, year):     # মূল উপায়
#         self.day = day
#         self.month = month
#         self.year = year
#
#     @classmethod
#     def from_string(cls, text):               # বিকল্প উপায়: "25-12-2026" থেকে
#         day, month, year = map(int, text.split("-"))
#         return cls(day, month, year)          # cls মানে Date
#
#     def show(self):
#         return f"{self.day}/{self.month}/{self.year}"
#
#
# d1 = Date(25, 12, 2026)                   # মূল উপায়
# d2 = Date.from_string("25-12-2026")       # বিকল্প উপায়, class থেকে সরাসরি
#
# print(d1.show())   # 25/12/2026
# print(d2.show())   # 25/12/2026
# # কখন @classmethod ব্যবহার করবে?
# # বিকল্পভাবে object বানানোর জন্য (যেমন from_string, from_dict)।
# # class-এর নিজের তথ্য পড়া বা বদলানোর জন্য, যেমন কতগুলো object বানানো হয়েছে তার হিসাব।


# # @staticmethod: class-এর ভেতরে থাক সাধারণ function 💫
# class MathHelper:
#     @staticmethod
#     def is_even(n):
#         return n % 2 == 0
#
#     @staticmethod
#     def celsius_to_fahrenheit(c):
#         return c * 9 / 5 + 32
#
#
# print(MathHelper.is_even(4))                   # True
# print(MathHelper.celsius_to_fahrenheit(100))   # 212.0


# # practice 📋
#
# class Phone:
#     def __init__(self, brand, battery):
#         self.brand = brand
#         self._battery = battery
#
#     @property
#     def battery(self):
#         return self._battery
#
#     @battery.setter
#     def battery(self, value):
#         if value < 0 or value > 100:
#             raise ValueError("Battery (0-100) এর বাইরে হতে হতে পারে না!")
#         self._battery = value
#
#     @property
#     def status(self):
#         if self._battery > 20:
#             return "ভালো আছে"
#         else:
#             return "কম চার্জ"
#
#     @classmethod
#     def from_text(cls, text):
#         brand,battery = text.split(",")
#         return cls(brand, int(battery))
#
#     @staticmethod
#     def is_valid_battery(level):
#         return 0 <= level <= 100
#
#
#
# p1 = Phone("Samsung", 55)
# print(p1.battery)
# p1.battery = 87
# print(p1.battery)
# print(p1.status)
# p2 = Phone.from_text("Nokia,50")
# print(p2.battery)
#
# print(Phone.is_valid_battery(150))
# print(Phone.is_valid_battery(50))
#
# # p1.battery = 150                # ValueError
# # p1.status = "ভালো"              # AttributeError (status শুধু পড়া যায়)


# practice 📋
class Rickshaw:
    def __init__(self, name, km):
        self.name = name
        self._km = km

    @property
    def km(self):
        return self._km

    @km.setter
    def km(self, value):
        if value < 0:
            raise ValueError("ঋণাত্মক মান গ্রহণযোগ্য নয়।")
        self._km = value

    @property
    def fare(self):
        return self._km * 15

    @classmethod
    def from_text(cls, text):
        name, km = text.split(",")
        return cls(name, int(km))

    @staticmethod
    def is_short_trip(km):
        return km <= 2


r1 = Rickshaw("Rony", 4)
print(r1.km)
print(f"ভাড়া = {r1.fare}")

r1.km = 7
print(r1.km)
print(r1.fare)

r2 = Rickshaw.from_text("Alif,8")
print(r2.km)
print(r2.name, r2.fare)

print(r1.is_short_trip(1.5))
print(r2.is_short_trip(5))


