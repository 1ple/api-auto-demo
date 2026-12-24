import requests

r = requests.get('http://wsmud2.cn/new.html')
print(type(r))
print(r.status_code)
print(type(r.text))
print(r.text)
print(r.cookies)