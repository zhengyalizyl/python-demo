import requests
url="https://www.baidu.com/img/flexible/logo/pc/result@2.png"
res=requests.get(url)
print(res)
if res.status_code==200:
    text=res.content
    print(text)
    with open("baidu.png","wb",encoding="utf-8") as f:
        f.write(text)