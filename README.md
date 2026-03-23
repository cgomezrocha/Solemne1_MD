# Solemne 1 - Minería de Datos 2026

## Análisis exploratorio del PIB de Chile con la API del World Bank

Este proyecto realiza un análisis exploratorio de datos (EDA) utilizando la API del World Bank. El indicador analizado corresponde al PIB de Chile en US$ corrientes (`NY.GDP.MKTP.CD`), con observaciones anuales entre 1976 y 2025.

## Dataset elegido

- **Fuente:** World Bank API
- **Indicador:** GDP (current US$)
- **País:** Chile
- **Período:** 1976–2025

## Preguntas planteadas

1. ¿El crecimiento del PIB de Chile ha sido sostenido o existen períodos de quiebre?
2. ¿La alta dispersión observada en la serie se explica por crecimiento acumulado o por valores atípicos?

## Principales hallazgos

- El PIB de Chile presenta una tendencia creciente en el largo plazo.
- Se identifican quiebres importantes en años como 1982 y 2020.
- La dispersión de la serie se explica principalmente por el crecimiento acumulado del PIB a través del tiempo.
- El promedio del PIB por década muestra un aumento sostenido en las décadas más recientes.

## Archivos

- `Api.py`: script principal
- `Solemne1_MD.ipynb`: notebook del análisis
- `requirements.txt`: dependencias del proyecto
- `outputs/`: gráficos exportados

## Ejecución

```bash
pip install -r requirements.txt
python Api.py