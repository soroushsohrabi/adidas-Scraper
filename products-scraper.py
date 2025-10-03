import requests
import json

products=[]
count=0
headers = {
    "Cookie":"_abck=78D56BB6D924DEB4DD13F44B6ABBFF98~-1~YAAQkYEyF5L4S6GZAQAAtG+wqg4KUVzEzjEICl4KbDY0m2yFELtnPGj15a579pCcPRJoCG1calfIlyCgHWiuFhv55FkG/PVGtniEFh9FRpPtORRL9xI+07isNlBOBADYiPebhKjaKpUZFLo68siEKStjUXKCDGF/oQRLJ/flMS+XnUlpKAKN7sX1NB2nAe+fwNK0hxp/9omlRRlTvURAZonSFaRnNTGRJZiw8jQpP85NDz+BJ4n9IJS0HPySD0s7oTPX+MCtUEbBRVcWbIc7IeRI0ZiZ4aEqb+qxO2U9wJr4mnoFbjnboeY+YtcbxX2cgKR34H9Xk1EdFaD0b5ynyw5I3Ry4Bm+wV1UBZ96z/6whrygYnTfRsCyNQtF9SbbcpX7xRZlh/T+kgh3X024pNtWncHMbL6inwabkk2JkwVsX6wC1XrJWWYsg~-1~-1~-1~-1~-1; ak_bmsc=A16D34E674F7E40FB077100361A5D0DC~000000000000000000000000000000~YAAQTw80F1blpqaZAQAAtFkfqx1PsqQ9ozuzGAN3LV8+S2eAkhP3spfK4HvZZLzcFeP6YMiF9cMVdHqm/FYO+zCY8AMfwG6KLDOWUgsNRau3uJuEbVSu+Zw0PSfhdxMTlyTQcE4htQh/+/9RgOxLkKktYc0a/PC6qDY0+AsghAvanFzE7bg0ZsG8QIYDn966X0y5hUAiLdaA2YfDPJIKiNO18KcwCETlwaFIz16XFxnOBqCnvUB0vZ0edylsHDk85p125OuBVbRQaUlg0zJtBwKiciMb/RMbs8Xf/Ja/c1vlZDQEEiwgxuKokEOYsKRvXIWGMj61xHWMTHIW7AUhohvEIWhsjL/Xz8dU4Q==; bm_sz=F8AF8737ABE10F9F20F3298E72F7438D~YAAQkYEyF5T4S6GZAQAAtG+wqh0n88txYJVXGa96jBAz2Z+R/kP8WOTLS30tr0/eE0Vn1PHDlVj7P5LRk+IuVOp0317VxZ38HQhHtBXzntyf6sSQfWbMXYO68wmglK4WmYBB76ExAjHDhqOX1Tk4GyK1SZAvQD398ss7yBJwhiNobzoljoPqJe/xCC/dT0FApp9hDbSWaJNysk5mU0hLC4VcI2opmoeGfTh034aS7TJP227BQudVfCinThFNIOZxAJk49is3GS1IGQ9kxdKqkgTWHaYgGNeJPyCAp/Zjyk+mytPEaj91mqCY/jidhOCVV9rGnQJrVBrdf7FbKDoFFx7ihC82NiwtsfCbm6MqOManxvIyIEDIlDMIp20H~3621426~3684166; akacd_phased_PLP=3936964472~rv=30~id=eae4955454e0090022f2633776fa6299; geo_coordinates=lat=39.0438, long=-77.4879; geo_country=US; geo_ip=54.86.50.139; geo_state=VA; onesite_country=US",
    "Cache-Control":"no-cache",
    "User-Agent":"PostmanRuntime/7.47.1",
    "Accept":"*/*",
    "Accept-Encoding":"gzip, deflate, br",
    "Connection":"keep-alive"
}
while True:
    url = "https://www.adidas.com/plp-app/_next/data/pnKWqxxYs93WqOc1EZHPs/us/men-running-shoes.json?start="+str(count)+"&path=us&taxonomy=men-running-shoes"
    web = requests.get(url,headers=headers)
    if web.status_code == 200:
        count += 48
        data=web.json()
        ms = data["pageProps"]["products"]
        products.append(ms)
    elif web.status_code == 404:
        break

data=json.dumps(products)
with open("mens_running_shoes.json", "w", encoding="utf-8") as f1:
    f1.write(data)