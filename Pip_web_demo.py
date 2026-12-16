import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/4")

print("Status code:", response.status_code)
data = response.json()
print("কাজের নাম:", data["title"])
print("সম্পন্ন হয়েছে?:", data["completed"])






