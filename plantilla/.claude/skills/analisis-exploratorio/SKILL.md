---
name: analisis-exploratorio
description: Procedimiento para explorar un conjunto de datos antes de analizarlo, con un informe con figuras (EXPLORACION.md). Úsala cuando haya datos nuevos o cambiados, cuando haya que describir unos datos o antes del preprocesamiento.
---

# Análisis exploratorio

El objetivo es conocer los datos antes de tocarlos: qué hay, si está bien y qué problemas pueden afectar a la hipótesis. Se describe y se señala; no se corrige ni se elimina nada.

## 1. Contexto

Lee `contexto/PROYECTO.md`, `contexto/HIPOTESIS.md`, `contexto/PARADIGMA.md`, `datos/LEEME.md` y la ficha del análisis y el plan, en `PIZARRA.md`. Anota qué columnas son la variable, la medida, el control y la unidad de análisis. Si no está claro, apúntalo como pregunta y sigue con lo que puedas.

## 2. Inventario sin abrir los archivos enteros

- Mira tamaño y formato de cada archivo antes de leerlo. Nunca vuelques un archivo completo en la conversación: inspecciónalo con código (esquema, primeras filas, recuentos, muestras).
- Hasta unos cientos de MB, pandas basta. Para archivos mayores o muchos archivos, usa lectura por partes o librerías que no cargan todo en memoria: polars en modo perezoso, DuckDB (consultas SQL directamente sobre CSV o Parquet) o pyarrow. Para matrices grandes, h5py o zarr. Para formatos de un campo, su librería: nibabel (neuroimagen), mne (EEG/MEG), anndata (célula única), tifffile (microscopía).
- Si falta una librería, no la instales: anótalo como pregunta y sigue con lo que haya.
- Calcula la huella sha256 de cada archivo.

## 3. Estructura

Filas, columnas, tipos, qué representa cada fila, claves, duplicados exactos y por clave. Cuenta cuántas veces se repite cada unidad (paciente, animal, proteína): las repeticiones no son observaciones independientes.

## 4. Calidad

Faltantes por columna y si siguen algún patrón; códigos que esconden faltantes (-999, 0, «NA»); valores imposibles o fuera de rango; categorías raras o escritas de varias formas; unidades.

## 5. Distribuciones

De las columnas que importan para la hipótesis: resumen (n, media, mediana, desviación, mínimo, máximo) e histograma. Señala los valores atípicos con la regla de 1,5 veces el rango intercuartílico (si el rango es 0, cuenta los valores distintos del más frecuente) e indica cuántos son. No los quites.

## 6. Relaciones

- Tamaño de cada grupo o tramo de la comparación y si están equilibrados.
- Relaciones entre la variable y posibles factores de confusión.
- **Si el plan es confirmatorio, no cruces la variable con la medida**: descríbelas por separado y dilo en el informe. Cruzarlas antes de fijar el plan es elegir el análisis viendo el resultado. Si es exploratorio, puedes cruzarlas.
- Si `DECISIONES.md` o `INDICE.md` muestran que estos datos ya se analizaron, dilo al principio del informe: la exploración llega después y no convierte en confirmatorio lo que se haga a continuación.

## 7. Figuras

En `figuras/eda_*.png`: una por pregunta, con título, ejes con unidades y n, y paleta apta para daltonismo. Las tablas de apoyo, en `tablas/eda_*.csv`. El código, en `00_exploracion.py`, que debe poder ejecutarse de nuevo de principio a fin. Al principio del script, apunta `MPLCONFIGDIR` a una carpeta temporal para que matplotlib no escriba fuera del proyecto.

## 8. Informe y ficha de datos

Escribe `EXPLORACION.md` en la carpeta del análisis con estos apartados:

1. Datos y huellas
2. Estructura
3. Calidad
4. Distribuciones (con figuras)
5. Relaciones (o por qué no se han cruzado)
6. Problemas encontrados, cada uno con cuántas filas afecta
7. Propuestas de preprocesamiento, sin aplicar
8. Preguntas para el investigador

El apartado 1 deja, para cada archivo, filas, columnas y huella sha256: es la referencia con la que los análisis siguientes comprueban que los datos no han cambiado. No escribas en `datos/`: `datos/LEEME.md` es del investigador.
