import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup

# url = "http://www.dr-chuck.com/page1.htm"
# url = "https://github.com/SergSkol"
url = "https://www.thesportsdb.com/sport/leagues"
html = urllib.request.urlopen(url).read()
soup = BeautifulSoup(html, 'html.parser')

# Retrieve all of the anchor tags
tags = soup('a')
for tag in tags :
  l = tag.get('href', '')
  if isinstance(l, str) and '../league/' in l :
    print(l[10:14] + ',')
