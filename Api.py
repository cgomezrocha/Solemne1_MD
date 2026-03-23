#Exportamos las librerias
import requests
import pandas as pd 
import json
import matplotlib.pyplot as plt

#Defino el URL de donde voy a sacar los datos 

URL = "https://api.worldbank.org/v2/country/CHL/indicator/NY.GDP.MKTP.CD?format=json"

response = requests.get(URL)

#Primer vistaso a la data
#print(response.text)
print("Código de estado:",response.status_code) #recuerda tiene que salir 200 para confirmar que salio bien.

#funcion para trasformar la dat de formato JSON en memoria
data = response.json()

#funcion para revisar el tipo de data
print("\nTipo de data:", type(data))

#Mostramos la metadata existente 
print("\nMetaData:", data[0])

#funcion de extracion de datos
topics = data[1]

#Convertimos los datos a DataFrame
df = pd.DataFrame(topics)

#Análisis de la data 

#-numero de filas y columnas
print("\nNúmero de filas y columnas:", df.shape)

#-tipos de variables
print("\nTipos de variables:\n", df.dtypes) 

#-conteo de valores nulos
print("\nValores nulos:\n", df.isnull().sum())

# Rango temporal
if "date" in df.columns:
    print("\nRango temporal:")
    print("Desde:", df["date"].min())
    print("Hasta:", df["date"].max())

# Vista general
print("\nPrimeras filas del dataset:\n", df.head())

#limpieza de data
# Seleccionamos columnas relevantes
df_limpio = df[["indicator", "country", "countryiso3code", "date", "value"]].copy()

# Extraemos el nombre del indicador y del país desde los diccionarios
df_limpio["indicator"] = df_limpio["indicator"].apply(lambda x: x["value"] if isinstance(x, dict) else x)
df_limpio["country"] = df_limpio["country"].apply(lambda x: x["value"] if isinstance(x, dict) else x)

# Convertimos tipos
df_limpio["date"] = pd.to_numeric(df_limpio["date"], errors="coerce")
df_limpio["value"] = pd.to_numeric(df_limpio["value"], errors="coerce")

# Eliminamos nulos en las variables clave
df_limpio = df_limpio.dropna(subset=["date", "value"])

# Ordenamos por fecha
df_limpio = df_limpio.sort_values(by="date")

print("\nDataset limpio:\n", df_limpio.head())

# Estadisticas descriptivas

print("\nEstadísticas descriptivas del PIB:")
print(df_limpio["value"].describe())

# Mapas

#Serie temporal
plt.figure(figsize=(10,5))

plt.plot(df_limpio["date"], df_limpio["value"], label="PIB Chile")

plt.title("Evolución del PIB de Chile (1976–2025)")
plt.xlabel("Año")
plt.ylabel("PIB (US$ corrientes)")
plt.legend()
plt.grid()

plt.show()

# Comparación entre grupos

# Crear columna de década
df_limpio["decada"] = (df_limpio["date"] // 10) * 10

# Promedio por década
df_decada = df_limpio.groupby("decada")["value"].mean()

# Gráfico
plt.figure(figsize=(10,5))

plt.bar(df_decada.index.astype(str), df_decada.values)

plt.title("Promedio del PIB por década en Chile")
plt.xlabel("Década")
plt.ylabel("PIB promedio (US$)")

plt.xticks(rotation=45)
plt.show()

# Distribución 

plt.figure(figsize=(8,5))

plt.hist(df_limpio["value"], bins=15)

plt.title("Distribución del PIB de Chile")
plt.xlabel("PIB (US$)")
plt.ylabel("Frecuencia")

plt.show()

# Grafico que muestra los cambios bruscos 
# Variación anual
df_limpio["crecimiento"] = df_limpio["value"].pct_change() * 100

plt.figure(figsize=(10,5))

plt.plot(df_limpio["date"], df_limpio["crecimiento"], color="red")

plt.title("Crecimiento anual del PIB (%)")
plt.xlabel("Año")
plt.ylabel("Variación %")

plt.axhline(0, linestyle="--")  # línea de referencia
plt.grid()

plt.show()