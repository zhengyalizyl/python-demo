import requests

url="https://movie.douban.com/top250"
headers={
   'User-Agent':"Mozilla/5.0"
}
res=requests.get(url,headers=headers)
data=res.text
with open("douban.html","w",encoding="utf-8") as f:
    f.write(res.text)