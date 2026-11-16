import requests
from bs4 import BeautifulSoup

site = requests.get('https://4pda.to/forum/index.php?showtopic=1125498').text

soup = BeautifulSoup(site, 'html.parser')


target_div = soup.find("div", class_="maintitle")
print(target_div)
print("maintitle" in str(soup))
print(site)