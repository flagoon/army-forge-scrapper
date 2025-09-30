from enum import Enum

API_URL = "https://army-forge.onepagerules.com/api/army-books"

def get_search_query(game_system):
    return f"?filters=official&gameSystemSlug={game_system['name']}&searchText=&page=1&unitCount=0&balanceValid=false&customRules=true&fans=false&sortBy=null"
