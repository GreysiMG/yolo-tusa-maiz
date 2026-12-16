# Evaluación de 120 modelos YOLO para medir la tusa de maíz

- `analisis.ipynb`: código fuente (Python), ya ejecutado
- `index.html`: página publicada con GitHub Pages
- `metricas_120_modelos.csv`: métricas de los 120 modelos
- `datos/`: medidas reales y predicciones (rutas relativas)

Para reproducir: `jupyter nbconvert --to notebook --execute --inplace analisis.ipynb && jupyter nbconvert --to html analisis.ipynb --output index && python estilo.py`
