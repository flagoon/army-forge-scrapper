from pathlib import Path

import json

army_seed = []
game_system_name = "age-of-fantasy"

def get_image(name):
    el = json.loads(Path("./" + game_system_name + "/0_" + game_system_name + "_images.json").read_text())
    for image in el:
        if image["name"] == name:
            return image["src"]
    return None

def get_units_list(units):
    unit_list = [{
        "name": unit["name"],
        "id": unit["id"],
        "bases": unit["bases"],
    } for unit in units]
    return unit_list

def list_all_armies():
    for army_book_path in Path("./").glob(game_system_name + "/*.json"):
        if army_book_path.name.startswith("0_"):
            continue
        army_book = json.loads(army_book_path.read_text())
        seed = {
            "name": army_book["name"],
            "background": army_book["background"],
            "backgroundFull": army_book["backgroundFull"],
            "factionId": army_book["factionId"],
            "factionName": army_book["factionName"],
            "factionRelation": army_book["factionRelation"],
            "units": get_units_list(army_book["units"]),
            "image": get_image(army_book["name"]),
        }
        army_seed.append(seed)
    output_file = Path(game_system_name + "/0_" + game_system_name + "_army_seed.json")
    output_file.write_text(json.dumps(army_seed, indent=4))

if __name__ == "__main__":
    list_all_armies()