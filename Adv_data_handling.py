# Step 1: List Comprehension ⬇️⬇️

# # সব দামে ১০% ছাড় দিয়ে নতুন list বানাতে চাও। Loop দিয়ে করলে:
#
# prices = [100, 250, 80, 500]
# discounted = []
# for p in prices:
#     discounted.append(p * 0.9)
# print(discounted)  # [90.0, 225.0, 72.0, 450.0]


# # একই কাজ comprehension দিয়ে
#
# prices = [100, 250, 80, 500]
# discounted = [p * 0.9 for p in prices]
# print(discounted)  # [90.0, 225.0, 72.0, 450.0]
# #Formula: 💫👀
# # [ কী বানাবে  for  প্রতিটা_item  in  কোথা_থেকে ]💫👀


# # Condition যোগ করা (filter)
# marks = [45, 28, 60, 33, 19, 80]
# passed = [m for m in marks if m >= 33]
# print(passed)  # [45, 60, 33, 80]


# # Condition + পরিবর্তন একসাথে
# marks = [45, 28, 60, 33, 19, 80]
# bonus = [m + 5 for m in marks if m >= 33]
# print(bonus)  # [50, 65, 38, 85]


# # , লম্বা শব্দগুলো বড় হাতের অক্ষরে:
# words = ["apple", "dog", "banana", "cat"]
# long_upper = [w.upper() for w in words if len(w) > 3]
# print(long_upper)


# # if-else (প্রতিটার জন্য আলাদা সিদ্ধান্ত)
# # যদি প্রতিটা item-এর জন্য দুই রকম ফল চাও, তাহলে if-else আগে লিখতে হয়:
# marks = [45, 28, 60, 33, 19, 80]
# status = ["Pass" if m >= 33 else "Fail" for m in marks]
# print(status)
# # মনে রাখার সূত্র:
# # if শেষে থাকলে → কিছু item বাদ যায় (filter)
# # if-else শুরুতে থাকলে → প্রতিটা item বদলায় (transform)


# # Nested comprehension (দুটো loop)
# # T-shirt-এর size আর color মিলিয়ে সব combination:
# sizes = ["S", "M"]
# colors = ["Red", "Blue"]
# items = [f"{c}-{s}" for s in sizes for c in colors]
# print(items)
# # Loop-এর ক্রম বাইরের থেকে ভেতরে: প্রথমে s, তারপর প্রতিটা s-এর জন্য সব c।


# # এই list থেকে যেসব ফল নাম a দিয়ে শুরু, সেগুলো বড় হাতের অক্ষরে নতুন list বানাও:
# fruits = ["apple", "mango", "avocado", "banana", "apricot"]
# a_upper = [f.upper() for f in fruits if f[0] == "a"]
# print(a_upper)




# # Step 2: Dict ও Comprehension ⬇️⬇️
# # { key: value  for  key, value  in  কোথা_থেকে }💫 formula
#
# prices = {"rice": 60, "oil": 180, "egg": 12, "milk": 90}
# # প্রতিটা জিনিসে ১০ টাকা ছাড় দিয়ে নতুন dict:
# discounted = {item: price - 10 for item, price in prices.items()}
# print(discounted)
#
# # শুধু ১০০ টাকার নিচের জিনিস রাখতে চাইলে if যোগ করো:
# cheap = {item: price - 10 for item, price in prices.items() if price < 100}
# print(cheap)
#
# # পরীক্ষার ফলাফলের উদাহরণ, পাস/ফেল:
# marks = {"rahim": 45, "karim": 28, "aki": 60}
# result = {name: ("Pass" if m >= 33 else "Fail") for name, m in marks.items()}
# print(result)




# Set Comprehension ⬇️⬇️
# ধরো ডেলিভারি অর্ডারে শহরের নাম এসেছে, কিছু বারবার:
# cities = {"Dhaka", "Madaripur", "Dhaka", "Faridpur", "Madaripur"}
# unique_cities = {c.upper() for c in cities}
# print(unique_cities)
# long_names = {c for c in cities if len(c) > 6}
# print(long_names)

# scores = {"rahim": 80, "karim": 45, "shuma": 92, "tania": 30}
# new_scores = {name: s for name, s in scores.items() if s > 50}
# print(new_scores)

# scores = {"rahim": 80, "karim": 45, "shuma": 92, "tania": 30}
# upper_name = {s.upper() for s in scores}
# print(upper_name)

# scores = {"rahim": 80, "karim": 45, "shuma": 92, "tania": 30}
# all_scores = {v for v in scores.values() if v > 50}
# print(all_scores)
# # তিনটা অবস্থা মনে রাখো:
# # scores বা scores.keys() → শুধু key (নাম)
# # scores.values() → শুধু value (নম্বর)
# # scores.items() → key আর value জোড়া



# Step 3: lambda ও map ⬇️⬇️
# lambda হলো নাম ছাড়া ছোট function, যা এক লাইনে লেখা হয়।
# সাধারণ function:
# def double(x):
#     return x * 2

# # একই কাজ lambda দিয়ে:
# double = lambda x: x * 2
# print(double(5))
# print(double(10))

# এখানে শুধু একটা expression লেখা যায়, একাধিক লাইন লেখা যায় না।

# # map(function, list) 🐍
# prices = [100, 250, 80, 500]
# discounted = list(map(lambda p: p -10, prices))
# print(discounted)
# # একই কাজ comprehension দিয়েও হয়:

# # Function-টা আগে থেকেই থাকলে lambda লাগে না:
# names = ["rahim", "karim", "shuma"]
# upper_name = list(map(str.upper, names))
# print(upper_name)

# সাধারণ ভুল
# list() না দিলে output দেখতে পাবে না, শুধু map object দেখাবে।
# lambda-র ভেতরে if বা একাধিক লাইন লিখতে গেলে error হয়। সেটা হলে normal def function লেখো।


# practice
names = ["rahim", "karim", "shuma"]
hlo_lis = list(map(lambda n: "Hello, " + n, names))
print(hlo_lis)




# Step 4: filter ও sorted (key সহ)⬇️⬇️

# # filter কী
# # filter(function, list) প্রতিটা item-এ শর্ত চালায়। শর্ত সত্য হলে item রাখে, নাহলে বাদ দেয়। তাই এটাকে "ছাঁকনি" ভাবতে পারো।
# # ধরো পরীক্ষার মার্কস, ৩৩-এর উপরে পেলে পাস:
# marks = [45, 28, 60, 33, 19, 80]
# passed = list(filter(lambda m: m >= 33, marks))
# print(passed)
# # একই কাজ comprehension দিয়ে: [m for m in marks if m >= 33]। দুটোর ফল একই।


# # sorted কী
# # sorted() একটা নতুন sorted list দেয়। মূল list বদলায় না।
# prices = [120, 45, 300, 80, 15]
# print(sorted(prices))
# print(sorted(prices, reverse= True))

# # key দিয়ে sort🐍
# # এখানে key বলে দেয় কোন নিয়মে sort হবে।
# items = [("rice", 60), ("oil", 180), ("egg", 12)]
# print(sorted(items, key=lambda x: x[1]))

# # নামের দৈর্ঘ্য অনুযায়ী sort করতে key=len লিখলেই হয়, lambda লাগে না:
# names = ["tripti", "Pri", "akif"]
# print(sorted(names, key=len))

# # Alphabet অনুযায়ী sort করতে গেলে বড় হাতের আর ছোট হাতের অক্ষর আলাদা হয়ে যায়।
# # তাই key=str.lower ব্যবহার করা ভালো:
# names_ = ["Banana", "apple", "cherry"]
# print(sorted(names_))
# print(sorted(names_, key=str.lower))



# # practice
# prices = [120, 45, 300, 80, 15]
# names = ["Rahim", "karim", "Shuma"]
#
# high_prices = list(filter(lambda p: p > 100, prices ))
# print(high_prices)
# print(sorted(prices))
#
# print(sorted(names, key=str.lower))



# Step 5: *args ও **kwargs ⬇️⬇️
# এই দুটো(*args ও **kwargs ) function-কে এমনভাবে লিখতে দেয়, যাতে কতগুলো জিনিস পাঠানো হবে আগে থেকে ঠিক করতে হয় না।

# # *args: যত খুশি positional argument 💫
# # * চিহ্ন দিলে function যত খুশি মান নেয়, আর সেগুলো একটা tuple হিসেবে জমা থাকে।
# # ধরো রেস্টুরেন্টের বিল। কতগুলো খাবার অর্ডার হবে আগে থেকে জানা নেই:
# def total_bull(*prices):
#     return sum(prices)
# print(total_bull(100, 250))
# print(total_bull(60, 30, 30, 180))
# # prices হলো একটা tuple, অর্থাৎ (100, 250) বা (60, 30, 30, 180)।


# # **kwargs: যত খুশি keyword argument 💫
# # ** চিহ্ন দিলে function নাম=মান জোড়ায় নেয়, আর সেগুলো একটা dict-এ জমা থাকে।
# # ধরো একজন student-এর তথ্য:
# def student_info(**details):
#     for key, value in details.items():
#         print(f"{key}: {value}")
#
# student_info(name="Rahim", roll= 11, dept= "CSE")


# # দুটো একসাথে 👀
# # Function-এ আগে সাধারণ argument, তারপর *args, তারপর **kwargs লেখা হয়:
# def order(customer, *items, **options):
#     print("Customer:", customer)
#     print("Items:", items)
#     print("Options:", options)
# order("Karim", "Burger", "Coke", delivery= "Fast", spicy= True)
#



# উল্টো ব্যবহার: list বা dict খুলে পাঠানো 🐍
# Function-এর বেলায় * আর ** জমা করে। কিন্তু call করার সময় list বা dict-এর
# আগে * বা ** দিলে সেটা খুলে আলাদা আলাদা মান হিসেবে যায়:

# def total_bill(*prices):
#     return sum(prices)
#
# nums = [1, 2, 3]
# print(total_bill(*nums))
# # * বাক্স খোলে, তাই Python-এর কাছে এটা হয়ে যায় total_bill(1, 2, 3)। ফল 6।

# def student_info(**details):
#     for key, value in details.items():
#         print(f"{key}: {value}")
#
# info = {"name": "Rahim", "roll": 12}
# student_info(**info)
# # এটা হয়ে যায় student_info(name="Rahim", roll=12)।



# Step 6: zip ও enumerate ⬇️⬇️

# # zip: দুটো list পাশাপাশি জোড়া বাঁধে 💫
# names = ["Rahim", "Karim", "Pri"]
# marks = [45, 28, 60]
# # print(list(zip(names, marks)))
# #
# # for names, marks in zip(names, marks):
# #     print(f"{names}: {marks}")
#
# print(dict(zip(names, marks)))
#
# # যদি দুটো list-এর দৈর্ঘ্য আলাদা হয়, zip ছোট list-এর শেষ পর্যন্ত যায়:
# print(list(zip(["a", "b", "c"], [1, 2])))  # [('a', 1), ('b', 2)]


# enumerate: item-এর সাথে নম্বর 💫
# enumerate প্রতিটা item-এর সাথে তার অবস্থান (index) দেয়। Index শুরু হয় 0 থেকে।
# ধরো একটা লাইনে দাঁড়ানো মানুষদের নম্বর দিতে চাও:
# names = ["Pri", "Surobi", "Azad"]
# # for index, name in enumerate(names):
# #     print(index, name)
#
# # মানুষ সাধারণত ১ থেকে গোনে। তাই start=1 লিখো:
# for i, name in enumerate(names, start=1):
#     print(f"{i}. {name}")

# # practice
# cities = ["Dhaka", "Madaripur", "Faridpur"]
# temps = [32, 30, 31]
# for c, t in zip(cities, temps):
#     print(f"{c}: {t}")
#
# for i, city in enumerate(cities, start=1):
#     print(f"{i}: {city}")

# # zip আর enumerate শুধু list-এর জন্য নয়। এরা যেকোনো iterable নিতে পারে,
# # অর্থাৎ যার উপর loop চালানো যায়। List, tuple, set, dict, string, range সব এতে পড়ে।
# # Dict: এখানে একটু সতর্ক থাকতে হবে। Dict-এর উপর সরাসরি loop চালালে শুধু key আসে।
# scores = {"Rahim": 45, "Karim": 28}
# for i, name in enumerate(scores, start=1):
#     print(i, name)
#
# for i, (name, mark) in enumerate(scores.items(), start=1):
#     print(i, name, mark)

