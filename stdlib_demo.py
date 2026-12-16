# import math
# import random
# import datetime
#
# # math: বৃত্তের ক্ষেত্রফল ও বর্গমূল
# radius = 7
# area = math.pi * radius ** 2
# print("বৃত্তের ক্ষেত্রফল:", round(area, 2))
# print("144 এর বর্গমূল:", math.sqrt(144))
#
# # random: লটারির মতো একজন বিজয়ী বাছাই
# customers = ["pri", "priyanka", "piu", "pori"]
# winner = random.choice(customers)
# print(winner)
#
# # datetime: এখনকার তারিখ ও সময়
# now_time = datetime.datetime.now()
# print("এখন সময়:", now_time.strftime("%d-%m-%y %H:%M:%S"))


# 4. os ⬇️  ( op = operating system )
# import os

# # ১. বর্তমান ওয়ার্কিং ডিরেক্টরি দেখা os.getcwd()
# print("Current Dir:", os.getcwd())

# ২. ডিরেক্টরি পরিবর্তন করা (পাথ না থাকলে FileNotFoundError দেয়)
# os.chdir("C:/Users/Name/Documents")

# # ৩. একটি ফোল্ডারের ভেতরের ফাইল ও ফোল্ডারের তালিকা দেখা os.listdir()
# print("Items:", os.listdir("."))
# # # এক ধাপ পেছনের (Parent) ফোল্ডারের ফাইল দেখতে চাইলে:
# # print("Items:", os.listdir(".."))

# ৪. একটি নতুন ফোল্ডার তৈরি করা (প্যারেন্ট ফোল্ডার থাকতে হবে)
#os.makedirs("demo_folder/sub_folder", exist_ok=True)
# শুধু এক লেভেলের ফোল্ডার বানাতে:
#os.mkdir("Sgl_fldr")

# # ৫. রিনেম বা মুভ করা
# os.rename("demo_folder/sub_folder", "demo_folder/rename_sub")

# ৬. খালি ডিরেক্টরি মুছে ফেলা
# os.rmdir("demo_folder/rename_sub")
# os.rmdir("demo_folder")
# os.rmdir("Sgl_fldr")

# # ফাইল তৈরি
# with open("sample.txt", "w", encoding= "utf-8") as f:
#     f.write("Python os module example.")
#
# # ফাইলের সাইজ (bytes) ও stat তথ্য
# print("Size (bytes):", os.path.getsize("sample.txt"))
# info = os.stat("sample.txt")
# print("St_size:", info.st_size)

# # ফাইল ডিলিট করা (নেস্টেড ফোল্ডারসহ মুছতে shutil.rmtree ব্যবহার করা ভালো) import shutil
# os.remove("sample.txt")

# # ডিরেক্টরির ভেতরে রিকার্সিভলি ঘোরা
# for root, dirs, files in os.walk("."):
#     for file in files:
#         print(os.path.join(root, file))


# import os
#
# full_path = os.path.join("project", "data", "report.csv")
# print("Joined Path:", full_path)
# print("Exists?:", os.path.exists(full_path))
# print("Is File?:", os.path.isfile(full_path))
# print("Is Dir?:", os.path.isdir("project"))
# print("Directory:", os.path.dirname(full_path))
# print("Basename:", os.path.basename(full_path))
#
# name, ext = os.path.splitext(full_path)
# print("Name without ext:", name, "| Extension:", ext)
# print("Absolute path:", os.path.abspath(full_path))

# import os
#
# os.environ["MODE"] = "production"
# print("Mode:", os.getenv("MODE"))
# print("Missing var:", os.getenv("NON_EXISTENT", "fallback_value"))
# print("OS Name:", os.name, "| CPU Count:", os.cpu_count(), "| PID:", os.getpid())


# 5. sys ⬇️  ( sys = system)
# # উপমা: দারোয়ানের খাতা। কোন Python version চলছে,
# # আর script-এর সাথে কী কী argument দেওয়া হয়েছে।
# import sys
# print("Python version:", sys.version_info.major, sys.version_info.minor)
# print("Script-এর argument:", sys.argv)
#
# # Python-এর ভার্সন দেখা
# print("Python Version:", sys.version)
#
# # একটি লিস্ট মেমোরিতে কত জায়গা নিয়েছে তা দেখা
# my_list = [1, 2, 3, 4, 5]
# print("Memory size:", sys.getsizeof(my_list), "bytes")
#
# # প্রোগ্রাম বন্ধ করা
# sys.exit("প্রোগ্রামটি এখানেই শেষ করা হলো।")


# # 6. json: ডেটা লেখা ও পড়া ⬇️ ( json = JavaScript Object Notation )
# import json
# student = {"name": "রহিম", "marks": [78, 85, 90]}
# text = json.dumps(student, ensure_ascii=False)      # dictionary → text
# print(text)
#
# back = json.loads(text)
# print("নাম:", back["name"])
#
# with open("student.json", "w", encoding="utf-8") as f:
#     json.dump(student, f, ensure_ascii=False, indent=2)


# # 7. csv: স্প্রেডশিটের মতো ডেটা  ( csv = comma-separated values ) ⬇️
# import csv
#
# with open("sales.csv", "w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow(["পণ্য", "দাম"])
#     writer.writerow(["চাল", 60])
#     writer.writerow(["ডাল", 120])
#
# with open("sales.csv", encoding="utf-8") as f:
#     for row in csv.reader(f):
#         print(row)


# # collections: গোনার সহজ উপায়
# from collections import Counter
#
# sold = ["চা", "বিস্কুট", "চা", "চা", "কফি", "বিস্কুট"]
# count = Counter(sold)
#
# print(count)                  # Counter({'চা': 3, 'বিস্কুট': 2, 'কফি': 1})
# print(count.most_common(1))   # সবচেয়ে বেশি বিক্রি: [('চা', 3)]

# # ৬. itertools: সব সম্ভাব্য জোড়া বানানো   Iteration Tools
# # উপমা: টি-শার্ট কেনার সময় রঙ আর সাইজের সব কম্বিনেশন দেখা।
# import itertools
#
# colors = ["লাল", "নীল"]
# sizes = ["S", "M"]
#
# for combo in itertools.product(colors, sizes):
#     print(combo)
# # ('লাল', 'S'), ('লাল', 'M'), ('নীল', 'S'), ('নীল', 'M')

