import json
import requests
from bs4 import BeautifulSoup
from pathlib import Path


def fetch_faction_images(game_system="grimdark-future"):
    url = f"https://www.onepagerules.com/universe/{game_system}"
    
    print(f"Fetching data from {url}...")
    
    response = requests.get(url)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.content, 'html.parser')

    faction_images = soup.find_all(class_='col-item__faction-cover-image')
    
    print(f"Found {len(faction_images)} faction images")
    
    images_data = []
    for img in faction_images:
        img_tag = img if img.name == 'img' else img.find('img')
        
        if img_tag:
            image_info = {
                "name": img_tag.get('alt', ''),
                "src": img_tag.get('src', '')
            }
            images_data.append(image_info)
            print(f"  - {image_info['name']}")
    
    # Save to JSON file
    output_file = Path(f"{game_system}/0_{game_system}_images.json")
    output_file.write_text(json.dumps(images_data, indent=4))
    
    print(f"\nSaved {len(images_data)} images to {output_file}")
    return images_data


if __name__ == "__main__":
    fetch_faction_images()

