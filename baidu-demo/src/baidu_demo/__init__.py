import requests


def main() -> None:
    print("Hello from baidu-demo!")
url ="https://www.baidu.com"
resp=requests.get(url)
print(resp.text)
with open("baidu_demo.html","w",encoding="utf-8") as f:
    f.write(resp.text)