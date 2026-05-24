from bs4 import BeautifulSoup
import requests
import pandas as pd

# source = requests.get(f"https://books.toscrape.com/catalogue/page-{page}.html")
# source.encoding = 'utf-8'
# source = source.text

books_data = []

for page in range(1,51):
    source = requests.get(f"https://books.toscrape.com/catalogue/page-{page}.html")
    source.encoding = 'utf-8'
    source = source.text
    soup = BeautifulSoup(source, 'lxml')
    # print(soup.prettify)

    for article in soup.find_all('article', class_='product_pod'):
        Title= article.h3.a['title']
        # print(Title)
        Detail= article.find('div', class_='product_price')
        Price = Detail.find('p',class_='price_color').text.strip()
        # print (Price)
        Availability = Detail.find('p',class_='instock availability').text.strip()
        # print (Availability)
        Rating = article.find('p')['class'][1]
        # print(Rating)

        book = {
        "Title": Title,
        "Price": Price,
        "Availability": Availability,
        "Rating": Rating
        }

        books_data.append(book)

df = pd.DataFrame(books_data)
df.to_csv("books_info.csv",encoding= 'utf-8-sig')
print ("csv downloaded successfully!!")
