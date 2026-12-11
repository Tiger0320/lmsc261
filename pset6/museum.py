import requests

headers = {
    "AIC-User-Agent": "museum-crawler (your_email@berklee.edu)",
    "User-Agent": "museum-crawler (your_email@berklee.edu)",
}

def format_and_print(data, min_year, max_year):
    art_data = data['data']

    for d in art_data:
        title = d['title']
        artist = d['artist_display']
        date = d['date_display']
        year = d['date_start']

        if year is not None and min_year <= year <= max_year:
            print(f"{title} is by {artist} which was displayed on {date}")


search = input("What would you like to search? ")
min_year = int(input("What's the minimum year you'd like to search? "))
max_year = int(input("What's the maximum year you'd like to search? "))

params = {
    'q': search,
    'fields': "title,artist_display,date_display,date_start"
}

response = requests.get(
    "https://api.artic.edu/api/v1/artworks/search",
    params=params,
    headers=headers
)

data = response.json()

format_and_print(data, min_year, max_year)