# চিহ্ন	       মানে

# \d	    যেকোনো সংখ্যা
# \w	    অক্ষর, সংখ্যা বা _
# \s	    space, tab, নতুন লাইন
# .	        যেকোনো অক্ষর (dot নয়, হুবহু dot লাগলে \.)
# +	        এক বা একাধিক
# *	        শূন্য বা একাধিক
# ?	        থাকলে বা না থাকলে
# {n}	    ঠিক n বার
# [ ]	    তালিকার যেকোনো একটা অক্ষর
# ^ আর $ দিয়ে পুরো লেখা যাচাই
# () দিয়ে অংশ আলাদা করা (groups)
# re.search(): লেখার যেকোনো জায়গায় মিল খোঁজে।
# re.match(): শুধু লেখার শুরু থেকে মিল খোঁজে।
# re.fullmatch(): পুরো লেখাটা pattern-এর সাথে মিলতে হবে।
# re.sub() দিয়ে লেখা বদলানো re.sub(pattern, replacement, text)
# # ⬇️
# # group(0) হলো পুরো মিল।
# # group(1), group(2) ইত্যাদি হলো প্রথম, দ্বিতীয় ইত্যাদি ()-এর ভেতরের অংশ।
# # groups() সব group একসাথে একটা tuple-এ দেয়।




# import re 
# text = "আমার 01612345678, বন্ধুর 01789012345, gf 01612345, email: pritommalo@gmail.com"

# pattern = r"\d{11}"

# # প্রথম মিল পাওয়া নম্বরটা
# result = re.search(pattern, text)
# print(result.group())

# # সব মিল পাওয়া নম্বর একটা list-এ
# numbers = re.findall(pattern, text)
# print(numbers)


# import re 
# text = "আমার 01612345678, বন্ধুর 01789012345, Pritam's gf 01612345678, wrong 01234834542, office 999247161"

# pattern = r"01[3-9]\d{8}"

# numbers = re.findall(pattern, text)
# print(numbers)



# # ইমেইল খোঁজা (\w, +, \.)   [\w.]+@\w+\.\w+ , \w dot ধরে না। সমাধান হলো [ ]-এর ভেতরে dot লিখে দেওয়া
# import re

# text = "Email: pritommalo@gmail.com, office@company.bd, test_user@yahoo.com, " \
# "(wrong: abc@, sami.khan@gmail.com), first.last-name@mail.com"

# pattern = r"[\w.]+@\w+\.\w+"

# emails = re.findall(pattern, text)
# print(emails)



# # re.search(): লেখার যেকোনো জায়গায় মিল খোঁজে।
# # re.match(): শুধু লেখার শুরু থেকে মিল খোঁজে।
# # re.fullmatch(): পুরো লেখাটা pattern-এর সাথে মিলতে হবে।
# import re 

# pattern = r"01[3-9]\d{8}"

# inputs = ["01712345678", "আমি 01712345678", "0171234567"]

# for s in inputs:
#     print(s, "->", bool(re.fullmatch(pattern, s)))

# text = "আমার নাম্বার 01712345678"
# print(re.match(pattern, text))
# print(re.search(pattern, text).group())


# # ⬇️
# # group(0) হলো পুরো মিল।
# # group(1), group(2) ইত্যাদি হলো প্রথম, দ্বিতীয় ইত্যাদি ()-এর ভেতরের অংশ।
# # groups() সব group একসাথে একটা tuple-এ দেয়।
# import re

# text = "যোগাযোগ: sami.khan@gmail.com"

# pattern = r"([\w.]+)@(\w+)\.(\w+)"

# m = re.search(pattern, text)

# print(m.group(0))
# print(m.group(1))
# print(m.group(2))
# print(m.group(3))
# print(m.groups())



# # ধাপ ৮: re.sub() দিয়ে লেখা বদলানো re.sub(pattern, replacement, text)
# import re

# text = "যোগাযোগ: 01712345678, অফিস: 01999999999, ভুল: 0123, ইমেল: pritommalo@gmail.com"

# pattern = r"01[3-9]\d{8}"
# pattern_e = r"[\w.]+@\w+\.\w+"

# masked = re.sub(pattern, "[HIDDEN]", text)
# masked_e = re.sub(pattern_e, "[EMAIL]", text)

# print(masked)
# print(masked_e)
# print(text)



# # \s মানে যেকোনো space, tab বা নতুন লাইন।
# # ? মানে আগের জিনিসটা থাকলে বা না থাকলে দুটোই ঠিক। (zero or one)
# # * মানে আগের জিনিসটা শূন্য বা একাধিক বার। (zero or more)
# # + মানে এক বা একাধিক বার।
# import re

# # \s+ দিয়ে অতিরিক্ত space পরিষ্কার করা
# messy = "   Pritam     Malo      "   # \t mean 1    tab
# clean = re.sub(r"\s+", " ", messy).strip()
# print(repr(clean))

# # ? দিয়ে +880 ঐচ্ছিক(optional) করা
# pattern = r"(\+880)?01[3-9]\d{8}"
# phones = ["+8801712345678", "01712345678"]

# for p in phones:
#     print(p, bool(re.fullmatch(pattern, p)))



# # # ধাপ ১০: ^ আর $ দিয়ে পুরো লেখা যাচাই 
# # ^ মানে লেখার শুরু, আর $ মানে লেখার শেষ। {3,15} মানে আগের জিনিসটা ৩ থেকে ১৫ বার।
# import re 

# # শুরু থেকে শেষ পর্যন্ত: ৩-১৫টা অক্ষর, সংখ্যা বা underscore
# pattern = r"^[a-zA-Z0-9_]{3,15}$"

# usernames = ["pritam_01", "PritamMalo", "Pritam!$", "ab", "this_name_is_too_long", "_testPritam"]

# for name in usernames:
#     print(name, "->", bool(re.search(pattern, name)))

    

# # practice
# import re 

# logs = [
#     "2026-12-14 06:10 | 01712345678 | login success",
#     "2026-12-14 06:30 | 01999999999 | payment failed",
#     "wrong line here",
#     "2026-12-15 09:00 | 01812345678 | logout"
# ]

# pattern = r"(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) \| (01[3-9]\d{8}) \| (.+)"

# for line in logs:
#     m = re.search(pattern, line)
#     if m:
#         date, time, phone, msg = m.groups()
#         print(date, time, phone, msg)
#     else:
#         print("Format not matched:", line)



# # practice 
# import re

# text = "যোগাযোগ: 01712345678, email: sami.khan@gmail.com, অফিস: 01999999999, office@company.bd"

# pattern_e = r"[\w.]+@\w+\.\w+"
# pattern_p = r"01[3-9]\d{8}"

# emails = re.findall(pattern_e, text)
# phones = re.findall(pattern_p, text)
# emails_h = re.sub(pattern_e, "[HIDDEN]", text)
# phones_h = re.sub(pattern_p, "[HIDDEN]", emails_h)

# print(emails)
# print(phones)
# print(phones_h)



# # re.compile() হলো একটি ফাংশন
# import re 

# # ১. প্যাটার্ন কম্পাইল করা (এখানে 'pattern' হলো একটি compiled object)
# pattern = re.compile(r"\d+")

# # ২. এখন এই compiled object দিয়ে বারবার কাজ করা যাবে
# text_1 = "আমার কাছে ৫০০ টাকা আছে।"
# text_2 = "আমার রোল নাম্বার ০১ এবং বয়স ২০।"

# print(pattern.findall(text_1))
# print(pattern.findall(text_2))


# flags 💫

# # re.IGNORECASE বা re.I
# import re
# text = "Python is great. I love PYTHON and python!"
# pattern = re.compile(r"python", re.I)
# print(pattern.findall(text))


# # re.MULTILINE বা re.M
# import re
# text = '''Apple is red
# Banana is yellow
# Abvocado is green'''
# # 'A' দিয়ে শুরু হওয়া লাইনগুলো খোঁজা
# pattern = re.compile(r"A\w+", re.M)     # (re.M না দিলে শুধু ['Apple'] আসত)
# print(pattern.findall(text))


# # re.DOTALL বা re.S
# import re

# html_text = "<div>Hello\nWorld</div>"

# # সাধারণত .* নিউলাইন (\n) পার হতে পারে না, কিন্তু re.DOTALL দিলে পারে
# pattern = re.compile(r"<div>(.*?)</div>", re.S)
# print(pattern.findall(html_text))



# # re.VERBOSE বা re.X
# import re
# # ফোন নম্বর খোঁজার জটিল প্যাটার্নকে ভেঙে লেখা
# phone_pattern = re.compile(r'''
#     (\+88)?       # দেশের কোড (ঐচ্ছিক)
#     01[3-9]       # অপারেটর কোড (013 থেকে 019)
#     \d{8}         # বাকি ৮টি ডিজিট
# ''', re.VERBOSE)
# match = phone_pattern.search("আমার নম্বর +8801712345678")
# print(match.group())  # আউটপুট: +8801712345678


# # চাইলে পাইপ সিম্বল | (Bitwise OR) ব্যবহার করে একসাথে একাধিক ফ্ল্যাগ যুক্ত 
# import re

# text = "START\nhello world\nEND"

# # এখানে IGNORECASE এবং DOTALL দুটি ফ্ল্যাগই একসাথে কাজ করবে
# pattern = re.compile(r"start(.*?)end", re.IGNORECASE | re.DOTALL)
# print(pattern.findall(text))


