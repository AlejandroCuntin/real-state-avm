#import packages
import random
import time
import requests
from bs4 import BeautifulSoup
import pandas as pd 

def read_url():
    """Read and give it back the URL from url.txt"""

    urls = []

    with open("url.txt", "r") as file:
        for line in file:
            url = line.strip()
            if url:
                urls.append(url)

    return urls


def read_agents():
        #creating a User Agent list

    user_agent_list = []
    with open("agents.txt", "r", encoding="utf-8") as file:
        for line in file:
            agent = line.strip()
            if agent:
                user_agent_list.append(agent)
    user_agent= random.choice(user_agent_list)
    return {"User-Agent": user_agent}


def get_html(url, session):
    """Get the url of the web page"""
    
    try:
        with session.get(url) as response:
            response.raise_for_status()
            print(response.status_code)
            return response.text
    except Exception as e:
        print(f"Error on URL. Why? {e}")
        return None

    return response.text


def extract_data(html):
    """Get HTML, proccess it & extract the buildings"""
    #create a BeautifulSoup object, which represents the document as a nested data structure
    #parse the page

    soup = BeautifulSoup(html, 'html.parser')

    apartments = soup.find_all("div", class_='ad-preview')
    apartments_list = [] 

    for i in apartments:
        #we want the price of the apartments, if its an oportunity and where is located
        price = i.find("span", class_="ad-preview__price")
        oportunity = i.find(class_="ad-preview__product-top-tag--Exclusive")
        where = i.find(class_="ad-preview__subtitle")
        characteristics = i.find_all("p", class_="ad-preview__char p-sm")

        if oportunity:
            clear_oportunity = oportunity.text.strip()
        else:
            clear_oportunity = "This apartment is not an oportunity"


        if price:
            clear_price = int(price.text.replace("€", "").replace(".", "").strip())
        else:
            clear_price= 0


        if where:
            clear_where=where.text.strip()
        else:
            clear_where="where"
    
        clear_meters = 0
        clear_rooms = 0

        for char in characteristics:
            texto = char.text.strip()
            
            if "m²" in texto:
                try:
                    clear_meters = int(texto.replace("m²", "").replace(".", "").strip())
                except Exception:
                    clear_meters = 0
            
            elif "hab" in texto:
                try:
                    clear_rooms = int(texto.replace("habs.", "").replace("hab.", "").strip())
                except Exception:
                    clear_rooms = 0


        data_of_apartment = {
            "price": clear_price,
            "oportunity": clear_oportunity,
            "ubication": clear_where,
            "meters": clear_meters,
            "rooms": clear_rooms    
        }

        apartments_list.append(data_of_apartment)

    return apartments_list

def export_csv(list_apartments):

    #convert the list to DataFrame of pandas
    df = pd.DataFrame(list_apartments)
    print(df)

    df.to_csv("./data/raw/apartments_raw.csv", sep=';', index=False, encoding='utf-8-sig')

def main():

    all_apartments = []  
    urls = read_url()

    for url in urls:
        #download 6 pages
        session = requests.Session()
        session.headers.update(read_agents())

        session.headers.update({
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "es-ES,es;q=0.8,en-US;q=0.5,en;q=0.3",
            "Referer": "https://www.google.com/",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1"
        })

        for page in range(1, 6):
            if page == 1:
                current_url = url
            else:
                current_url = f"{url}{page}/"
            
            html = get_html(current_url, session)
            if not html:
                print("new city")
                break

            data_extracted = extract_data(html)
        
            if len(data_extracted) == 0:
                print("find no apartments on this page")
                break

            all_apartments.extend(data_extracted)      

            time.sleep(random.randint(3,7))

    export_csv(all_apartments)

if __name__ == "__main__":
    main()

