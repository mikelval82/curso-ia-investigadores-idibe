# Prompt: refinar tu pregunta en una sola conversación

## Qué hace

Recorre los mismos cinco pasos que la ficha [refinar tu pregunta](ficha-refinar-pregunta.md), pero con un único texto que pegas al empezar. Claude para al final de cada paso y espera tu visto bueno.

Úsalo cuando quieras repetir el proceso en otra conversación o en tu propio proyecto. Necesitas lo mismo que en la ficha: Zotero conectado a Claude, conectores de búsqueda y la skill de `skills/grilling/`.

Al terminar deja guardado `REFINAR_PREGUNTA.md`, que es el punto de partida del [prompt de diseño experimental](prompt-diseno-experimental.md).

---

## El prompt

Cambia lo que va entre `[corchetes]`.

```
Quiero refinar la pregunta inicial de mi proyecto siguiendo cinco pasos, uno cada vez.
No pases al siguiente paso sin que yo lo confirme.

## Contexto
- Pregunta inicial: [¿Podemos fiarnos de AlphaFold en los bolsillos de unión?]
- Lo que he leído: mi colección de Zotero «[AlphaFold · bolsillos de unión]» y sus
  subcolecciones (sobre todo los artículos con la etiqueta «lectura obligatoria»).
  Incluye también lo que he guardado desde [ResearchRabbit y Consensus].

## Reglas para toda la sesión
- Cada afirmación sobre un artículo lleva su referencia (autor, año) y, si puedes, la
  página o el pasaje. Si no lo encuentras en el texto, dilo; no lo completes de memoria.
- No inventes artículos, cifras ni DOI. Si un dato no está, escribe «no consta».
- Distingue siempre lo que dice el artículo de lo que deduces tú.
- No modifiques nada en Zotero.
- Escribe en español, frases cortas.

## Paso 1. Matriz de evidencia
Construye una tabla con una fila por artículo leído y estas columnas:
| Artículo (autor, año) | Qué afirma | Con qué datos (n, conjunto, método) | Limitación principal | Dónde lo dice |
Para cada artículo, dime qué has leído: texto completo, fragmentos o solo el resumen.
Al final, en tres o cuatro líneas: en qué coinciden los artículos y en qué discrepan.
Para.

## Paso 2. Posible hueco
A partir de la matriz, propón UN posible hueco: algo que ninguno de estos artículos
responde. Formúlalo como hipótesis, nunca como un hecho:
«Hipótesis de hueco: parece que nadie ha comprobado … porque …».
Indica qué filas de la matriz lo sugieren y qué te hace dudar de él.
Para.

## Paso 3. Buscar lo que tumbaría el hueco
Busca activamente si alguien ya lo ha hecho: primero en los artículos de mi colección
que no están en la matriz, después en [Consensus, PubMed y bioRxiv] y en los artículos
que citan a los de la matriz. Dime qué búsquedas has hecho (consulta literal y fuente)
y qué has encontrado.
- Si alguien ya lo ha respondido: enséñame la referencia, añádela a la matriz y
  VUELVE AL PASO 2 con un hueco nuevo.
- Si no encuentras nada: dilo con su alcance («en estas fuentes y con estos términos
  no aparece»), no como prueba de que no existe.
Para.

## Paso 4. Grilling
Lee entero skills/grilling/SKILL.md y dime qué archivo has leído. Si no lo encuentras,
avísame y para: no lo sustituyas por otra skill.
Interrógame sobre el hueco y la pregunta: qué mediría exactamente, contra qué lo
comparo, con qué datos cuento y qué resultado me haría cambiar de idea.
Estas indicaciones mandan sobre la skill:
- De una en una, con tu respuesta recomendada en cada pregunta; decido yo.
- Lenguaje sencillo; si una pregunta es muy técnica, explícala con un ejemplo.
- No lances subagentes.
Termina cuando no queden decisiones abiertas o cuando yo diga «para».

## Paso 5. Pregunta revisada
Escribe:
1. La pregunta inicial.
2. La pregunta revisada, concreta y medible.
3. Qué la ha hecho cambiar: qué fila de la matriz, qué búsqueda del paso 3 y qué
   respuesta del grilling.
4. Lo que queda sin resolver.
Separa lo que he decidido yo de lo que propones tú.

Cuando te dé el visto bueno, guarda la matriz, los huecos descartados (con el artículo
que los descartó) y la pregunta revisada en REFINAR_PREGUNTA.md, en la carpeta del
proyecto.
```

---

## Compruébalo

- Abre dos artículos de la matriz y mira si dicen lo que pone la tabla.
- En el paso 3, Claude te tiene que dar las consultas literales. «No he encontrado nada» sin consultas no vale.
- En el paso 4, Claude te tiene que decir que ha leído `skills/grilling/SKILL.md`.
