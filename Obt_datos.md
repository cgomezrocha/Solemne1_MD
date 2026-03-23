## 1. Obtención de Datos

Para este análisis se utilizó la API del World Bank, la cual permite acceder a indicadores económicos por país mediante solicitudes REST. En este caso, se consultó el indicador **PIB (current US$)** para Chile, lo que permite analizar la evolución temporal del tamaño de su economía en dólares corrientes.

La elección de esta fuente se fundamenta en que:

- Proporciona datos oficiales y ampliamente utilizados en análisis económicos.
- Permite acceder a series temporales estructuradas de manera sencilla.
- Entrega variables numéricas y temporales adecuadas para realizar análisis exploratorio de datos, visualizaciones e identificación de patrones.

Fuente:  
https://datahelpdesk.worldbank.org/knowledgebase/topics/125589

Endpoint utilizado:  
`https://api.worldbank.org/v2/country/CHL/indicator/NY.GDP.MKTP.CD?format=json`

---

## Hipótesis inicial

Se plantea como hipótesis inicial que el PIB de Chile presentará una tendencia general creciente en el largo plazo, aunque con ciertos períodos de caída o desaceleración asociados a crisis económicas nacionales o internacionales.

Además, se espera encontrar:

- una evolución no lineal del PIB,
- variaciones importantes entre décadas,
- posibles quiebres en períodos específicos,
- y una dispersión elevada en los valores debido al crecimiento acumulado de la economía a través del tiempo.

Esta hipótesis es preliminar y será contrastada posteriormente con el análisis exploratorio y las visualizaciones.

---

## Análisis inicial de los datos

A partir de la consulta realizada a la API, se obtuvo un dataset con **50 filas y 8 columnas**, correspondiente a observaciones anuales del PIB de Chile entre **1976 y 2025**. Sin embargo, al revisar los valores nulos, se detecta que la columna `value` presenta **1 dato faltante**, por lo que la serie efectiva para el análisis numérico contiene **49 observaciones válidas**.

Las variables presentes son:

- `indicator`: indicador consultado.
- `country`: país asociado al registro.
- `countryiso3code`: código ISO del país.
- `date`: año de observación.
- `value`: valor del PIB en dólares corrientes.
- `unit`: unidad de medida.
- `obs_status`: estado de observación.
- `decimal`: precisión decimal informada por la fuente.

En cuanto a los tipos de datos, se observa una combinación de variables categóricas y numéricas. En particular, `value` corresponde a una variable numérica continua (`float64`), mientras que `date` aparece inicialmente como texto (`str`), por lo que requiere transformación para facilitar el análisis temporal.

Respecto al alcance del dataset, se trata de una serie temporal de largo plazo, lo que permite analizar tendencias, variabilidad y posibles comportamientos anómalos del PIB chileno. La calidad general de los datos es buena, ya que solo se detecta un valor faltante en la variable principal de interés, mientras que el resto de las columnas no presenta nulos.

En síntesis, el dataset presenta una estructura adecuada para análisis exploratorio, visualización temporal y estudio de patrones económicos de largo plazo en Chile.

---

## 2. Limpieza y transformación de datos

Para el análisis se seleccionaron las columnas `indicator`, `country`, `countryiso3code`, `date` y `value`, ya que concentran la información esencial del dataset: el indicador económico, el país, el año y el valor observado del PIB.

Además, fue necesario aplicar las siguientes transformaciones:

- Se extrajo el valor textual de las columnas `indicator` y `country`, dado que originalmente estaban almacenadas como diccionarios dentro del DataFrame.
- Se convirtió la variable `date` a formato numérico, ya que venía como texto y debía ser tratada como variable temporal.
- Se convirtió la variable `value` a formato numérico para permitir cálculos estadísticos y visualizaciones.
- Se eliminaron los registros con valores nulos en `value`, debido a que el PIB es la variable central del análisis y no resultaba adecuado imputarla sin evidencia adicional.

Esta decisión de no imputar tiene sentido en este dataset específico, ya que se trata de una serie anual relativamente pequeña y un valor imputado podría distorsionar la tendencia real, especialmente si el dato faltante corresponde a un año reciente o económicamente atípico.

Finalmente, se ordenaron los registros por año para asegurar una lectura cronológica correcta de la serie.

---

## 3. Análisis Exploratorio (EDA)

### Preguntas analíticas

A partir de la exploración inicial del dataset surgieron las siguientes preguntas:

**Pregunta 1:**  
Al revisar la serie temporal del PIB de Chile entre 1976 y 2025, se observa un rango muy amplio entre el valor mínimo y el valor máximo. ¿El crecimiento del PIB ha sido sostenido o existen períodos específicos de quiebre o desaceleración dentro de la serie?

**Pregunta 2:**  
Las estadísticas descriptivas muestran una diferencia importante entre la mediana y los cuartiles superiores, además de una desviación estándar elevada. ¿Esta dispersión se debe a un crecimiento progresivo de largo plazo o a la presencia de años atípicos con valores inusualmente altos o bajos?

Estas preguntas se fundamentan en observaciones concretas del dataset: la amplitud del rango del PIB, la existencia de un valor faltante y la alta variabilidad de la serie.

### Estadísticas descriptivas

Las estadísticas descriptivas del PIB muestran lo siguiente:

- **Cantidad de observaciones válidas:** 49
- **Promedio:** 1.28e+11 US$
- **Mediana:** 7.83e+10 US$
- **Desviación estándar:** 1.09e+11 US$
- **Mínimo:** 1.05e+10 US$
- **Máximo:** 3.36e+11 US$

Estos resultados indican una dispersión considerable en la serie. La diferencia entre la media y la mediana sugiere una distribución asimétrica hacia la derecha, lo que es coherente con un proceso de crecimiento económico acumulado en el tiempo.

### Identificación de comportamientos anómalos

El amplio rango entre el valor mínimo y máximo del PIB, junto con la elevada desviación estándar, sugiere que existen años que se alejan significativamente de los primeros niveles observados en la serie. Sin embargo, en este caso, estos valores altos no necesariamente deben interpretarse como errores u outliers problemáticos, sino como parte del crecimiento histórico del PIB en el largo plazo.

Aun así, resulta relevante examinar visualmente períodos donde la trayectoria muestre caídas, estancamientos o cambios bruscos en la pendiente, ya que esos puntos pueden reflejar eventos económicos relevantes.

### Comparación entre variables

Dado que este dataset contiene una sola variable económica principal (`value`) para un solo país, la comparación más pertinente no es entre grupos, sino entre momentos del tiempo. Por ello, la variable `date` cumple un rol central para analizar la evolución del PIB y relacionar los cambios observados con posibles eventos macroeconómicos.

### Decisiones descartadas

Durante el análisis se consideraron algunas alternativas que finalmente se descartaron:

- Se descartó realizar correlaciones entre variables, ya que el dataset no contiene múltiples indicadores numéricos comparables dentro del mismo endpoint.
- Se descartó un análisis por grupos o países, dado que el dataset actual contiene únicamente información de Chile.
- Se descartó imputar el valor nulo del PIB, porque al tratarse de una serie económica anual, una imputación simple podría introducir sesgos en la interpretación temporal.

### 4. Interpretación de Resultados

- Respondan las preguntas analíticas planteadas en el paso 3, apoyándose en las visualizaciones.
- **Contrasten sus resultados con la hipótesis inicial** que escribieron antes de extraer los datos: ¿qué se cumplió? ¿qué no? ¿qué encontraron que no esperaban? Si todo resultó exactamente como esperaban, probablemente no miraron los datos con suficiente profundidad.
- Describan algo en los datos que **contradiga o matice** lo que esperaban encontrar, explicando por qué les sorprendió. Esto debe ser específico — fechas, países, variables, magnitudes concretas del dataset que usaron.
- Señalen al menos **una limitación real** del análisis: no una limitación genérica ("los datos pueden tener errores"), sino algo concreto que encontraron en *sus* datos — un período sin cobertura, un país con valores sospechosos, una variable que hubiera sido útil y no estaba disponible.

Una extensión natural de este análisis sería incorporar otros países o indicadores, como inflación o desempleo, para entender mejor las causas de los cambios observados en el PIB.

---