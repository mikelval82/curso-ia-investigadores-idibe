# Sesión 3 · Prepara tu proyecto antes de venir

**Objetivo.** Llegar al 16 de diciembre con la carpeta de tu proyecto abierta en Claude, tus datos dentro y Python listo. Unos 15 minutos. **Hazlo en casa:** en clase no habrá tiempo.

Necesitas:

- Claude con suscripción (o Codex, si sigues el curso con él).
- **uv**, que instalaste en la sesión 1.
- Opcional: Zotero conectado a Claude, también de la sesión 1 ([ficha](https://github.com/mikelval82/curso-ia-investigadores-idibe/blob/main/sesion1/ZOTERO_Y_CLAUDE.md)).

## 1. Crea la carpeta de tu proyecto

1. Descarga la [plantilla](https://github.com/mikelval82/curso-ia-investigadores-idibe/raw/main/descargas/PLANTILLA.zip) y extráela.
2. Cambia el nombre de la carpeta `mi-proyecto` por el de tu proyecto y guárdala donde trabajes habitualmente.

✔ Dentro ves `AGENTS.md`, `MANUAL.html` y las carpetas `contexto/`, `datos/` y `analisis/`. También hay carpetas ocultas (`.claude`, `.agents`, `.codex`): no hace falta verlas ahora.

## 2. Copia tus datos

Copia en `datos/` los datos que quieras analizar. Antes, mira la ficha [¿Qué datos puedo usar?](https://github.com/mikelval82/curso-ia-investigadores-idibe/blob/main/sesion1/QUE_DATOS_PUEDO_USAR.md): nada de datos de pacientes ni resultados que no puedas compartir.

Escribe en `datos/LEEME.md` qué es cada archivo, de dónde viene y si se puede compartir. Basta con unas líneas.

**Si no tienes datos que puedas usar,** descarga la [carpeta de la sesión](https://github.com/mikelval82/curso-ia-investigadores-idibe/raw/main/descargas/SESION_03.zip) y copia los tres archivos de su carpeta `datos/` en la `datos/` de tu proyecto (sustituye `LEEME.md`). Son las dos tablas del caso de AlphaFold que verás en la demostración.

## 3. Crea el entorno de Python

Abre una terminal en la carpeta de tu proyecto:

- **Windows:** abre la carpeta, haz clic en la barra de direcciones, escribe `powershell` y pulsa Intro.
- **Mac:** clic derecho en la carpeta → Servicios → Nuevo terminal en la carpeta. Si no aparece, abre Terminal, escribe `cd ` (con un espacio), arrastra la carpeta a la ventana y pulsa Intro.
- **Linux:** clic derecho en la carpeta → Abrir en un terminal.

Ejecuta estas dos órdenes, una detrás de otra:

```
uv venv --python 3.12
uv pip install pandas scipy matplotlib
```

✔ Aparece una carpeta `.venv`. No modifica el Python de tu ordenador. Si tus datos necesitan otras librerías (por ejemplo, para imágenes de microscopía), el asistente te las propondrá en clase.

## 4. Abre la carpeta con el asistente

| Con | Cómo |
|---|---|
| **App de Claude** | Pestaña **Code** → elige la carpeta de tu proyecto |
| **App de Codex** | Abre la carpeta de tu proyecto como proyecto nuevo |
| **VS Code** | Archivo › Abrir carpeta, y después la extensión de Claude Code o de Codex |

Si te pregunta si confías en la carpeta, di que sí: es la tuya.

## 5. Comprueba que todo funciona

Escribe:

```
Lee AGENTS.md y el contexto. Dime qué has entendido y qué falta.
Comprueba también que el Python de .venv tiene pandas, scipy y matplotlib.
No cambies nada.
```

✔ Te dice que casi todo el contexto está «pendiente» (lo rellenarás en clase) y que el entorno de Python está listo.

## Si algo falla

| Síntoma | Qué hacer |
|---|---|
| `uv` no se reconoce | Cierra la terminal y ábrela de nuevo. Si sigue, repite el paso de uv de la [receta de la sesión 1](https://github.com/mikelval82/curso-ia-investigadores-idibe/blob/main/sesion1/RECETA_ENTORNO.md) |
| El asistente no encuentra `AGENTS.md` | Has abierto la carpeta de encima. Abre la que contiene `AGENTS.md` |
| No encuentra `.venv` | Repite el paso 3 en la carpeta del proyecto, no en otra |
| No sabes si tus datos se pueden usar | Usa los datos de ejemplo y pregúntalo en clase |
