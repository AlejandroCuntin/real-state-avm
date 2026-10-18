#import packages
import random
import re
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
        #the tag text carries the real label (Oportunidad, Exclusivo, Céntrico...)
        oportunity = i.find(class_=re.compile(r"ad-preview__product-top-tag"))
        where = i.find(class_="ad-preview__subtitle")
        characteristics = i.find_all("p", class_="ad-preview__char p-sm")

        link_tag = i.find("a", href=True)
        #links come as "/venta/..." -> make them absolute to be usable as key
        detail_url = requests.compat.urljoin("https://www.pisos.com", link_tag["href"]) if link_tag else None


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
        clear_bathrooms = 0
        has_elevator = 0
        has_garage = 0
        has_terrace = 0
        is_bajo = 0
        clear_floor = None

        for char in characteristics:
            text = char.text.strip()
            low = text.lower()

            if "m²" in text:
                try:
                    clear_meters = int(text.replace("m²", "").replace(".", "").strip())
                except Exception:
                    clear_meters = 0

            elif "hab" in low:
                try:
                    clear_rooms = int(re.sub(r"[^\d]", "", text))
                except Exception:
                    clear_rooms = 0

            elif "baño" in low:
                try:
                    clear_bathrooms = int(re.sub(r"[^\d]", "", text))
                except Exception:
                    clear_bathrooms = 0

            #floor as a number: "1ª planta" -> 1, "Bajo" -> 0
            elif "planta" in low:
                digits = re.sub(r"[^\d]", "", text)
                clear_floor = int(digits) if digits else None

            elif "ascensor" in low:
                has_elevator = 1
            elif "garaje" in low or "parking" in low:
                has_garage = 1
            elif "terraza" in low:
                has_terrace = 1
            #case-insensitive: the web writes "Bajo" with capital B
            elif "bajo" in low:
                is_bajo = 1
                clear_floor = 0
            


        data_of_apartment = {
            "price": clear_price,
            "oportunity": clear_oportunity,
            "ubication": clear_where,
            "meters": clear_meters,
            "rooms": clear_rooms,
            "bathrooms": clear_bathrooms,
            "floor": clear_floor,
            "elevator": has_elevator,
            "garage": has_garage,
            "terrace": has_terrace,
            "bajo": is_bajo,
            "url": detail_url,
        }

        apartments_list.append(data_of_apartment)

    return apartments_list


def extract_detail(html):
        """Extract extra caracteristis of apartments"""

        soup = BeautifulSoup(html, "html.parser")

        detail = {
            "garage_detail": 0,
            "terrace_detail": 0,
            "elevator_detail": 0,
            "storage": 0,
            "pool": 0,
            "orientation": None,
            "year_built": None,
            "energy_cert": None,
        }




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

