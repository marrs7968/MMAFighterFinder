import requests
import re
from bs4 import BeautifulSoup
import time

headers = {'User-Agent': 'MMAFighterFinder/1.0'}

def scrape_fighter(id):
    url = f'https://www.sherdog.com/fighter/{id}'
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print(f'Failed to retrieve data for fighter ID {id}')
        return None
    
    soup = BeautifulSoup(response.text, 'html.parser')

    # print(soup.prettify())
    fighter_info = soup.find_all('div', class_='fighter-info')
    #print(fighter_info[0])

    name = fighter_info[0].find('h1').text.strip()
    nationality = fighter_info[0].find('strong', itemprop='nationality').text.strip()
    locality = fighter_info[0].find('span', itemprop='addressLocality').text.strip()
    age = fighter_info[0].find(string='AGE').find_next('b').text.strip()
    height = fighter_info[0].find('b', itemprop='height').text.strip()
    weight = fighter_info[0].find('b', itemprop='weight').text.strip()
    weight_class = fighter_info[0].find(string=re.compile('CLASS')).find_next('a', href=True).text.strip()
    wins = fighter_info[0].find('span', string='Wins').find_next('span').text.strip()
    losses = fighter_info[0].find('span', string='Losses').find_next('span').text.strip()

    print(f'Name: {name}')
    print(f'Age: {age}')
    print(f'Nationality: {nationality}')
    print(f'Locality: {locality}')
    print(f'Height: {height}')
    print(f'Weight: {weight}')
    print(f'Weight Class: {weight_class}')
    print(f'Wins: {wins}')
    print(f'Losses: {losses}')

if __name__ == "__main__":
    scrape_fighter(472219)