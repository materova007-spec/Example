import pandas as pd
url = "https://archive.ics.uci.edu/static/public/186/data.csv"
df= pd.read_csv(url)
print ("primeros registros de dataset: ")
print (df.head())

subset = df [df["quality"].isin([5,6,7])]

print("tamaño del nuevo dataframe: ")
print(subset.shape)

print("conteo por calidad")
