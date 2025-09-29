import json
import requests

from pathlib import Path
from variables import API_URL, SEARCH_QUERY

def get_urls():
    url = API_URL + SEARCH_QUERY
    response = requests.get(url)
    data = response.json()
    return [API_URL + "/" + item['uid'] + "?gameSystem=2" for item in data]

def write_army_book_to_file(data):
    output_file = Path("./army-books/" + data['uid'] + ".json")
    output_file.parent.mkdir(exist_ok=True, parents=True)
    output_file.write_text(json.dumps(data, indent=4))

def get_army_book(url):
    response = requests.get(url)
    data = response.json()
    return data

def main():
    urls = get_urls()
    for url in urls:
        data = get_army_book(url)
        write_army_book_to_file(data)

if __name__ == "__main__":
    main()