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


# ধাপ ৮: re.sub() দিয়ে লেখা বদলানো re.sub(pattern, replacement, text)
import re

text = "যোগাযোগ: 01712345678, অফিস: 01999999999, ভুল: 0123, ইমেল: pritommalo@gmail.com"

pattern = r"01[3-9]\d{8}"
pattern_e = r"[\w.]+@\w+\.\w+"

masked = re.sub(pattern, "[HIDDEN]", text)
masked_e = re.sub(pattern_e, "[EMAIL]", text)

print(masked)
print(masked_e)
print(text)

