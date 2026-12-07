# ANN · título

| Hipótesis | Deriva de | Tipo | Estado | Cierre | Versión del código |
|---|---|---|---|---|---|
| Hx | ANN o ninguno | exploratorio o confirmatorio | abierto | fecha | etiqueta Git `ANN` |

## Respuesta corta

Dos o tres frases que respondan a la pregunta.

## Datos de origen

| Archivo | Filas usadas | Huella sha256 |
|---|---|---|

## Qué se ha hecho

Decisiones del investigador (filas, medida, comparación, prueba) y desviaciones del plan, si las hubo.

## Resultados

Efecto, IC 95 %, n y unidad de análisis; p si hay contraste. Tablas en `tablas/`.

## Figuras

## Interpretación

Separada de los resultados: qué creemos que significa.

## Límites

## Revisión

Resumen de `REVISION.md` y qué se corrigió. Si se usaron, lo principal de `BIBLIOGRAFIA.md` y `PANEL.md`.

## Cómo reproducirlo

```
git checkout ANN
.venv/bin/python analisis/ANN_.../01_preprocesado.py
.venv/bin/python analisis/ANN_.../02_analisis.py
.venv/bin/python analisis/ANN_.../03_figuras.py
```

Entorno: versión de Python y librerías (`requirements.txt`).
