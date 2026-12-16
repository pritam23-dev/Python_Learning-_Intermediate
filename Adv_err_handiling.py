# try:
#     age = int(input("আপনার বয়স লিখুন: "))
# except ValueError as e:
#     print("সমস্যা:", e)

# try:
#     num1 = int(input("Enter 1st num: "))
#     num2 = int(input("Enter 2nd num: "))
#     print(num1 / num2)
# except ValueError:
#     print("plz, enter int/float num!")
# except ZeroDivisionError:
#     print("Division by 0 is not defined!")


# # ধাপ ২: Custom Exception তৈরি ⬇️
# class InsufficientBalanceError(Exception):
#     def __init__(self, balance, amount):
#         self.balance = balance
#         self.amount = amount
#         super().__init__(
#             f"ব্যালান্স {balance} টাকা, কিন্তু {amount} টাকা তোলা যাবে না"
#         )
#
# def withdraw(balance, amount):
#     if amount > balance:
#         raise InsufficientBalanceError(balance, amount)
#     return balance - amount
#
# try:
#     new_balance = withdraw(500, 800)
#     print("নতুন ব্যালেন্স:", new_balance)
#
# except InsufficientBalanceError as e:
#     print("দুঃখিত:", e)
#     print("বর্তমান ব্যালেন্স:", e.balance)


# # ধাপ ৩: raise দিয়ে নিজে error ছোড়া ⬇️
# def set_age(age):
#     if age < 0:
#         raise ValueError("বয়স ঋণাত্মক হতে পারে না")
#     return age
#
# try:
#     new_age = set_age(-5)
#     print(new_age)
# except ValueError as e:
#     print("ভুল:",e)


# practice 📋1,2,3

# def check_password_length(password):
#     if len(password) < 8:
#         raise ValueError("pass 8 digit er kom not allow!")
#     return True
#
# print(check_password_length("11223344"))

# def divide(a,b):
#     if b == 0:
#         raise ValueError("b শূন্য হতে পারে না")
#     return a / b
#
# try:
#     result = divide(10,0)
#     print(result)
# except ValueError  as e:
#     print("ভুল:", e)

# def calculate_average(total, count):
#     try:
#         return total / count
#     except ZeroDivisionError :
#         print("লগ: count শূন্য ছিল, গড় হিসাব করা যাবে না")
#         raise
#
# try:
#     print(calculate_average(500, 0))
# except ZeroDivisionError:
#     print("মূল প্রোগ্রাম: ব্যবহারকারীকে জানানো হলো")


# ধাপ ৪: assert দিয়ে শর্ত যাচাই ⬇️

# x = 5
# assert x > 0, "x ধনাত্মক হতে হবে"
# print("চেক পাস হয়েছে")

# def set_discount(price, discount):
#     assert 0 <= discount <= 100, "ছাড় ০ থেকে ১০০-এর মধ্যে হতে হবে"
#     return price - price * discount / 100
#
# print(set_discount(1000, 10))
# print(set_discount(1000, 150))

# # practice
# def check_age(age):
#     assert age > 0, "বয়স ধনাত্মক হতে হবে"
#     return age
# set_age = check_age(7)
# print("বয়স:", set_age)
#
# def calculate_salary(hours):
#     assert hours <= 24, "কাজের সময় ২৪ ঘণ্টার বেশি হবে না।"
#     return hours * 100
#
# result = calculate_salary(33)
# print("মোট বেতন:", result)
# # assert শুধু ডেভেলপার নিজের ভুল ধরার জন্য ব্যবহার করে।
# # ব্যবহারকারীর ইনপুট যাচাই করতে সবসময় if + raise লেখো, কারণ সেটা -O-এর সময়েও কাজ করে।


import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("প্রোগ্রামটি সফলভাবে শুরু হয়েছে।")
logging.warning("ইন্টারনেট স্পিড কিছুটা স্লো।")
logging.error("ডেটাবেজের সাথে কানেক্ট করা যাচ্ছে না!")


