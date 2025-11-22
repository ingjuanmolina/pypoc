import requests
import os
from PIL import Image, ImageTk

def get_planet_details(planet_id):
    """
    Fetches planet data and loads the corresponding image.
    Returns a tuple of (data, planet_image).
    Raises requests.exceptions.RequestException on network errors.
    """
    api_url = f"https://swapi.dev/api/planets/{planet_id}/?format=json"
    
    # Fetch data from the API
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()  # Raise an exception for bad status codes
    data = response.json()

    # Load the corresponding image
    image_path = os.path.join("images", f"planet{planet_id}.jpeg")
    planet_image = None
    try:
        img = Image.open(image_path)
        img.thumbnail((300, 300))  # Resize image to fit
        planet_image = ImageTk.PhotoImage(img)
    except FileNotFoundError:
        planet_image = None  # Handle missing image gracefully

    return data, planet_image