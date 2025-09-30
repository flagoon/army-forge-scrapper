import json
import requests

from pathlib import Path
from variables import API_URL, get_search_query

game_systems = [
    {"name": "age-of-fantasy", "id": 4}, 
    {"name": "grimdark-future", "id": 2}
]

def format_name(name):
    return name.replace(" ", "_").lower()

def get_urls(game_system):
    url = API_URL + get_search_query(game_system) 
    response = requests.get(url)
    data = response.json()
    return [API_URL + "/" + item['uid'] + "?gameSystem=" + str(game_system['id']) for item in data]

def write_army_book_to_file(data, game_system_name):
    output_file = Path("./" + game_system_name + "/" + format_name(data['name']) + ".json")
    output_file.parent.mkdir(exist_ok=True, parents=True)
    output_file.write_text(json.dumps(data, indent=4))

def get_army_book(url):
    response = requests.get(url)
    data = response.json()
    return data

def main():
    for game_system in game_systems:
        urls = get_urls(game_system)
    
        for url in urls:
            data = get_army_book(url)
            write_army_book_to_file(data, game_system['name'])

if __name__ == "__main__":
    main()