import re 

text = "আমার নাম্বার 01612345678, email: pritommalo@gmail.com"

result = re.search("01612345678", text)

print(result)
print(result.group())

