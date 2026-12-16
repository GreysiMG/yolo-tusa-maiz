# Evaluación de 120 modelos YOLO para medir la tusa de maíz

**Autora:** Greysi Jennifer Manosalva Gonzales

- `analisis.ipynb`: código fuente (Python), ya ejecutado; incluye la configuración de Quarto
- `estilo.scss`: tema de la página
- `index.html`: página publicada con GitHub Pages
- `metricas_120_modelos.csv`: métricas de los 120 modelos
- `datos/`: medidas reales y predicciones (rutas relativas)

Para reproducir (Python 3.10+, Quarto 1.4+):
```
pip install -r requirements.txt
```
```
jupyter nbconvert --to notebook --execute --inplace analisis.ipynb
quarto render analisis.ipynb --output index.html
```
