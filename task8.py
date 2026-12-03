import pandas as pd
anime=pd.read_csv('/home/joha/Загрузки/anime-dataset-2023.csv.zip')
anime['Score']=pd.to_numeric(anime['Score'],errors='coerce')
anime=anime.dropna(subset=['Score','Name'])
global_mean=anime['Score'].mean()
anime['Name']=anime['Name'].str.lower().str.findall(r'[a-zа-яё]+')
anime=anime.explode('Name')
anime=anime[anime['Name'].str.len()>2]
result=anime.groupby('Name')['Score'].agg(['mean','count'])
result=result[result['count']>=10]
result['difference']=result['mean']-global_mean
result=result.sort_values(by='difference',ascending=False)
print('Общий средний рейтинг:',round(global_mean,3))
print(result)
