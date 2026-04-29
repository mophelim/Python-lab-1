from bs4 import BeautifulSoup
import requests

def parse():
    url='https://omgtu.ru/news/'
    page = requests.get(url)

    #проверяем подключение (должно код 200 вернуть)
    print(page.status_code)

    #передаем страницу в суп
    soup = BeautifulSoup(page.text, "html.parser")

    #все заголовки аш3 в массив (из каждого найденного тега выделяем текст)
    headers = [h3.text.strip() for h3 in soup.find_all('h3', class_='news-card__title')]

    #проверяем что записалось
    print(headers)

    #записываем в файл, каждый элемент на новой строке для красоты
    with open("news.txt", "w") as f:
        for line in  headers:
            f.write(line + "\n")

parse()




    

    