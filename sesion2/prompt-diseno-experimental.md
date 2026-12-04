# Prompt: diseñar el paradigma experimental

## Qué hace

Convierte tu pregunta revisada en un diseño de estudio: hipótesis, variables, muestra, procedimiento, controles y plan de análisis. Claude propone y tú decides. En esta conversación no se ejecuta ningún análisis.

Parte de `REFINAR_PREGUNTA.md`, el archivo que deja el [prompt para refinar la pregunta](prompt-refinar-pregunta.md). Si refinaste la pregunta con la [ficha](ficha-refinar-pregunta.md), sustituye ese archivo por `ENTREGA.md`.

---

## El prompt

```
Quiero diseñar el paradigma experimental que responda a mi pregunta revisada.
Trabaja por pasos y no pases al siguiente sin que yo lo confirme.
En esta sesión no se ejecuta ningún análisis: solo se diseña.

## Contexto
- Lee REFINAR_PREGUNTA.md: la pregunta revisada, la matriz de evidencia y lo que
  quedó sin resolver.
- Los métodos de los artículos de la matriz son la referencia: cuando propongas una
  decisión de diseño, di qué artículo hace algo parecido y en qué te separas de él.

## Reglas para toda la sesión
- Las decisiones son mías. Tú propones con tu recomendación y su motivo; yo decido.
- Los hechos los buscas tú (qué datos públicos existen, cuántos casos hay, qué
  herramienta se usa); no me los preguntes si puedes comprobarlos.
- No inventes conjuntos de datos, cifras ni referencias. Si algo no consta, dilo.
- Todo criterio (inclusión, umbral, análisis) se fija ANTES de ver resultados.
- Escribe en español, frases cortas.

## Paso 1. Hipótesis y predicción
- Reescribe la pregunta como hipótesis contrastable.
- Escribe qué resultado la apoyaría y qué resultado la tumbaría, con números si se
  puede (umbral, dirección del efecto).
Para.

## Paso 2. Variables
Tabla con:
| Variable | Tipo (independiente / dependiente / control / confusora) | Cómo se mide | Unidad o escala | Fuente |
Señala qué variables podrían confundir el resultado y cómo las controlarías.
Para.

## Paso 3. Muestra y datos
- De dónde salen los casos y con qué criterios de inclusión y exclusión.
- Cuántos casos hacen falta y por qué (cálculo de potencia o, si no se puede, el
  motivo y el mínimo razonable).
- Cómo se evita el sesgo de selección y la fuga de información entre datos de
  entrenamiento y de prueba, si aplica.
Para.

## Paso 4. Procedimiento y controles
- Los pasos del experimento en orden, con las herramientas y sus parámetros.
- Al menos un control positivo (dónde debería funcionar) y uno negativo o de
  referencia (contra qué se compara). Explica qué permite concluir cada uno.
- Qué partes tienen aleatoriedad y cómo se fijan (semillas, repeticiones).
Para.

## Paso 5. Plan de análisis
- La prueba estadística principal, por qué esa y con qué umbral.
- Análisis secundarios, separados del principal.
- Qué harás con los casos que fallen o queden fuera.
Para.

## Paso 6. Amenazas y viabilidad
- Lista de amenazas a la validez (interna, externa, de constructo) y qué se hace
  con cada una.
- Viabilidad con mis medios: tiempo, cálculo, datos accesibles.
- Un piloto pequeño que permita comprobar el procedimiento antes del experimento
  completo.
Para.

## Paso 7. Grilling
Lee entero skills/grilling/SKILL.md y dime qué archivo has leído. Aplícalo al diseño
completo: preguntas de una en una, con tu respuesta recomendada, hasta que no queden
decisiones abiertas o yo diga «para». No lances subagentes.

## Paso 8. Documento final
Guarda en DISENO_EXPERIMENTAL.md:
1. Pregunta, hipótesis y predicción.
2. Variables, muestra, procedimiento, controles y plan de análisis.
3. Amenazas, viabilidad y piloto.
4. Decisiones tomadas en el grilling y su motivo.
5. Lo que queda abierto.
Si existe SEGUIMIENTO.md, añade una nota con la fecha y las decisiones principales.
```

---

## Compruébalo

- Cada decisión de diseño tiene que llevar su motivo y, si lo hay, el artículo que hace algo parecido.
- El resultado que tumbaría la hipótesis tiene que estar escrito antes del procedimiento.
- Si no te da tiempo al grilling, sustituye el paso 7 por: «Hazme diez preguntas difíciles sobre este diseño, de una en una».
