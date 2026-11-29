import pandas as pan
anime = pan.read_csv('/home/joha/Загрузки/anime-dataset-2023.csv.zip')
anime['Score'] = pan.to_numeric(anime['Score'], errors='coerce')
anime = anime.dropna(subset=['Score'])
anime['Genres'] = anime['Genres'].str.split(', ')
anime = anime.explode('Genres')
result = anime.groupby('Genres')['Score'].mean()
result = result.sort_values(ascending=False)
print(result)
