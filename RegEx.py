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


# Anchor	ডিফল্ট আচরণ (Single-line)	         re.MULTILINE ফ্ল্যাগ থাকলে
# ^	        স্ট্রিংয়ের একদম শুরু	                     প্রতিটি লাইনের শুরু
# $	        স্ট্রিংয়ের একদম শেষ(বা শেষের \n-এর আগে)	      প্রতিটি লাইনের শেষ
# \A	    স্ট্রিংয়ের একদম শুরু	                      স্ট্রিংয়ের একদম শুরু (পরিবর্তন হয় না)
# \Z	    স্ট্রিংয়ের একদম শেষ	                         স্ট্রিংয়ের একদম শেষ (পরিবর্তন হয় না)
# ছোট হাতের অক্ষর (\d, \w, \s) যা ম্যাচ করে, বড় হাতের অক্ষর (\D, \W, \S) ঠিক তার উল্টোটা ম্যাচ করে।

#          নাম	             সিনট্যাক্স	                        শর্ত
# Positive Lookahead	    A(?=B)	            A ম্যাচ করবে, যদি তার পরে B থাকে
# Negative Lookahead	    A(?!B)	            A ম্যাচ করবে, যদি তার পরে B না থাকে
# Positive Lookbehind	    (?<=B)A	            A ম্যাচ করবে, যদি তার আগে B থাকে
# Negative Lookbehind	    (?<!B)A	            A ম্যাচ করবে, যদি তার আগে B না থাকে

#1 \bword\b (পুরো শব্দ)
#2 \bword (শব্দের শুরুতে)
#3 word\b (শব্দের শেষে)






# BASIC ⬇️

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


# INTERMEDIATE ⬇️

# 1. re.compile() হলো একটি ফাংশন 💫
# import re 

# # ১. প্যাটার্ন কম্পাইল করা (এখানে 'pattern' হলো একটি compiled object)
# pattern = re.compile(r"\d+")

# # ২. এখন এই compiled object দিয়ে বারবার কাজ করা যাবে
# text_1 = "আমার কাছে ৫০০ টাকা আছে।"
# text_2 = "আমার রোল নাম্বার ০১ এবং বয়স ২০।"

# print(pattern.findall(text_1))
# print(pattern.findall(text_2))


# 2. flags 💫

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



# 3. Named groups 💫. বেসিক সিনট্যাক্স (?P<name>pattern)
# import re 

# text = "Today's date is 2026-12-14"

# # Named groups তৈরি করা হলো: year, month, এবং day
# pattern = re.compile(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})")
# match = pattern.search(text)

# if match:
#     print(match.group('year'))
#     print(match.group('month'))
#     print(match.group('day'))


#     # ২. সব গ্রুপকে একসাথে Python Dictionary হিসেবে পাওয়া
#     print(match.groupdict())
#     # match.groupdict() মেথডটি সবচেয়ে কাজের, কারণ dict = json

#     # ৩. আগের মতো ইনডেক্স নম্বর দিয়েও অ্যাক্সেস করা যায়
#     print(match.group())
#     print(match.group(0))
#     print(match.group(1))
#     print(match.groups())


# 8. Backreference 💫  , (?P=name) , \g<name> , \1
# import re 

# text = "hello hello world"
# pattern = re.compile(r"(?P<word>\w+)\s+(?P=word)")

# match = pattern.search(text)
# if match:
#     print("Repeated word:", match.group('word'))

# text = "Date: 2026-12-14"
# pattern = r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})"
# # \g<name> ব্যবহার করে ফরম্যাট পরিবর্তন
# new_text = re.sub(pattern, r"\g<day>/\g<month>/\g<year>", text)
# print(new_text)


# import re

# html = "<h1>Hello World</h1>"

# # এখানে (h[1-6]) হলো ১ নম্বর গ্রুপ, তাই শেষে \1 ব্যবহার করা হয়েছে
# pattern = re.compile(r"<(h[1-6])>.*?</\1>")

# match = pattern.search(html)
# if match:
#     print("Valid tag:", match.group(0))  # Output: Valid tag: <h1>Hello World</h1>



# 4. Non-capturing group (?:...). 💫

# import re

# url = "https://example.com"
# # (?:https?) অংশটি ম্যাচ করবে, কিন্তু ক্যাপচার করবে না

# pattern = re.compile(r"(?:https?)://([\w.]+)")
# match = pattern.search(url)

# print(match.groups())       # Output: ('example.com',)
# print(match.group(1))       # Output: example.com (সরাসরি ১ নম্বর গ্রুপেই মূল ডেটা পাওয়া গেল!)


# # ক) OR অপারেটর (|) ব্যবহারের সময়
# import re
# text = "I have a cat and a dog"
# # 'cat' অথবা 'dog' ম্যাচ করবে, কিন্তু আলাদা গ্রুপ বানাবে না
# pattern = re.compile(r"I have a (?:cat|dog)")
# print(pattern.findall(text))


# # খ) কোয়ান্টিফায়ার (+, *, ?, {n}) ব্যবহারের সময়
# import re
# text = "ababab"

# # 'ab' প্যাটার্নটি ৩ বার আছে কি না চেক করছে, ক্যাপচার না করেই
# pattern = re.compile(r"(?:ab){3}")
# print(pattern.search(text).group(0))

# # গ) re.findall() এর ফলাফল পরিষ্কার রাখতে
# import re
# text = "apple pie, banana pie"
# # সাধারণ গ্রুপ দিলে শুধু 'apple' ও 'banana' আসবে
# print(re.findall(r"(apple|banana) pie", text))      # Output: ['apple', 'banana']
# # Non-capturing গ্রুপ দিলে পুরো ম্যাচটি আসবে
# print(re.findall(r"(?:apple|banana) pie", text))    # Output: ['apple pie', 'banana pie']



# 5. Greedy আর non-greedy 💫

# # Greedy Matching (ডিফল্ট আচরণ)  (লোভী) 
# import re 
# html = "<div>Hello</div><div>World</div>"
# # এখানে .* একটি Greedy প্যাটার্ন
# pattern = re.compile(r"<div>.*</div>")
# match = pattern.search(html)
# print(match.group(0))           # Output: <div>Hello</div><div>World</div>
# print(pattern.findall(html))    # ['<div>Hello</div><div>World</div>']


# # # Non-greedy বা Lazy Matching (অলস)
# # যেকোনো কোয়ান্টিফায়ারের শেষে একটি প্রশ্নবোধক চিহ্ন ? বসালে সেটি Non-greedy হয়ে যায়। 
# # এটি প্রথম যেখানে শর্ত পূরণ হয়, সেখানেই থেমে যায়।
# import re
# html = "<div>Hello</div><div>World</div>"
# # এখানে .*? হলো Non-greedy প্যাটার্ন
# pattern = re.compile(r"<div>.*?</div>")
# match = pattern.search(html)
# print(match.group(0))           # Output: <div>Hello</div>

# # সবগুলো আলাদা আলাদা পেতে findall() ব্যবহার করলে:
# print(pattern.findall(html))    # Output: ['<div>Hello</div>', '<div>World</div>']


# # ধরুন একটি বাক্যে দুটি কোটেশন মার্কের ভেতরের কথা আলাদা করতে হবে:
# import re
# text = 'He said "Hello" and then she said "HI".'
# # Greedy: প্রথম " থেকে একদম শেষের " পর্যন্ত নেবে
# print(re.findall(r'".*"', text))        # Output: ['"Hello" and then she said "Hi"']

# # Non-greedy: প্রতিটি জোড়া " " আলাদাভাবে নেবে
# print(re.findall(r'".*?"', text))       # Output: ['"Hello"', '"Hi"']



# 6. Word boundary \b 💫

# import re 
# text = "A black cat sitting on a scatter mat."
# print(re.findall(r"cat", text))  # Output: ['cat', 'cat'] (এখানে 'scatter'-এর ভেতরের 'cat'-ও চলে এসেছে!)

#1 \b ব্যবহার করে সার্চ করলে:
# import re 
# text = "A black cat sitting on a scatter mat."
# print(re.findall(r"\bcat\b", text))     # Output: ['cat'] (শুধুমাত্র আলাদা শব্দ 'cat' ম্যাচ হয়েছে)

# (বিভিন্ন পজিশন) \b কীভাবে কাজ করে?
#1 \bword\b (পুরো শব্দ)
#2 \bword (শব্দের শুরুতে)
#3 word\b (শব্দের শেষে)
# import re
# text = "cat caterpillar bobcat scatter"

# print(re.findall(r"\bcat", text))   # Output: ['cat', 'cat'] (cat ও caterpillar-এর শুরু)
# print(re.findall(r"cat\b", text))   # Output: ['cat', 'cat'] (cat ও bobcat-এর শেষ)

# # Non-word Boundary (\B) কী? \b-এর ঠিক উল্টো হলো \B। 
# # এটি তখনই ম্যাচ করে যখন প্যাটার্নটি কোনো শব্দের সীমানায় থাকে না (অর্থাৎ শব্দের মাঝখানে থাকে)।
# import re
# text = "cat scatter bobcat"
# # এমন 'cat' খুঁজবে যার আগে ও পরে কোনো সীমানা নেই (অর্থাৎ শব্দের একদম ভেতরে)
# print(re.findall(r"\Bcat\B", text))   # Output: ['cat'] (শুধু 'scatter'-এর ভেতরের অংশটি ম্যাচ হয়েছে)



# 7. Lookaround = Lookahead এবং Lookbehind Assertions , 💫
# এগুলোও \b-এর মতোই Zero-width assertion—অর্থাৎ এগুলো কোনো অক্ষর খরচ করে না, কেবল পজিশন চেক করে।

# ১. Lookahead (সামনে কী আছে তা চেক করা)

# # ক) Positive Lookahead (?=...)
# # কোনো প্যাটার্নের ঠিক পরে নির্দিষ্ট কিছু থাকলেই কেবল ম্যাচ করবে।
# import re
# text = "width: 100px, height: 50em, margin: 20px"
# # সংখ্যা (\d+) ম্যাচ করবে, যদি তার ঠিক পরে 'px' থাকে
# pattern = re.compile(r"\d+(?=px)")
# print(pattern.findall(text))

# # খ) Negative Lookahead (?!...)
# # কোনো প্যাটার্নের ঠিক পরে নির্দিষ্ট কিছু না থাকলেই কেবল ম্যাচ করবে।
# import re
# text = "width: 100px, height: 50em, margin: 20px"
# # সংখ্যা (\d+) ম্যাচ করবে, যদি তার ঠিক পরে 'px' না থাকে
# pattern = re.compile(r"\b\d+(?!\d|px)")
# print(pattern.findall(text))


# ২. Lookbehind (পেছনে কী আছে তা চেক করা)

# # ক) Positive Lookbehind (?<=...)
# # কোনো প্যাটার্নের ঠিক আগে নির্দিষ্ট কিছু থাকলেই কেবল ম্যাচ করবে।
# import re
# text = "Price: $500, Discount: 50, Tax: $25"
# # সংখ্যা ম্যাচ করবে, যদি তার ঠিক আগে '$' থাকে
# pattern = re.compile(r"(?<=\$)\d+")
# print(pattern.findall(text))
# # Output: ['500', '25']


# # খ) Negative Lookbehind (?<!...)
# # কোনো প্যাটার্নের ঠিক আগে নির্দিষ্ট কিছু না থাকলেই কেবল ম্যাচ করবে।
# import re
# text = "Price: $500, Discount: 50, Tax: $25"
# # সংখ্যার আগে '$' এবং কোনো ডিজিট না থাকলে ম্যাচ করবে
# pattern = re.compile(r"(?<![\$\d])\d+")
# print(pattern.findall(text))


#          নাম	             সিনট্যাক্স	                        শর্ত
# Positive Lookahead	    A(?=B)	            A ম্যাচ করবে, যদি তার পরে B থাকে
# Negative Lookahead	    A(?!B)	            A ম্যাচ করবে, যদি তার পরে B না থাকে
# Positive Lookbehind	    (?<=B)A	            A ম্যাচ করবে, যদি তার আগে B থাকে
# Negative Lookbehind	    (?<!B)A	            A ম্যাচ করবে, যদি তার আগে B না থাকে







# # problem_1
# import re
# text = "Call me at 01712345678 or 01898765432. Invalid: 01234567890, 12345, 017123456789"
# pattern = re.compile(r"\b01[3-9]\d{8}\b")       # without \b = 017123456789 add hoto
# print(pattern.findall(text))


# problem_2
import re

log = "[2026-12-15 23:40:12] ERROR: Database connection failed!"

pattern = re.compile(r"\[(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2})\] (?:ERROR:) (?P<message>.+)")
match = pattern.search(log)

print(match.groupdict())

