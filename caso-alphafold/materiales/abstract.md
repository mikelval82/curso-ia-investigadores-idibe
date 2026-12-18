# Abstract

<!-- ¿Qué pregunta responde el trabajo? -->

La confianza de AlphaFold (pLDDT) se usa a menudo como señal de que un modelo sirve para hacer
docking. Comprobamos si eso es cierto separando dos preguntas sobre los mismos complejos: si la
confianza avisa de la calidad geométrica del bolsillo, y si avisa del acierto de la pose.

<!-- ¿Qué datos y métodos usaste? -->

Sobre 374 complejos derivados del conjunto PoseBusters medimos el pLDDT medio de los residuos
del bolsillo y la desviación del bolsillo modelado frente al experimental. Sobre una muestra de
90 complejos acoplamos cada ligando dos veces con AutoDock Vina, sobre el modelo de AlphaFold y
sobre la estructura experimental como control, con la misma caja y el mismo ligando.

<!-- ¿Cuál es el resultado principal? -->

La confianza predice bien la geometría del bolsillo (Spearman −0,56; con pLDDT ≥ 90, mediana de
0,95 Å y 92 % por debajo de 2 Å). No predice el acierto del docking: Spearman −0,20 (p = 0,12).
El acierto cae del 72 % sobre la estructura experimental al 17 % sobre el modelo, y de los 21
complejos con el bolsillo a menos de 1 Å del experimental que Vina resuelve con la estructura
buena, sobre el modelo solo acierta en 8. Cambiar solo el tamaño de la caja de búsqueda mueve el
acierto del 12 % al 17 %.

<!-- ¿Qué aporta respecto a lo publicado? -->

El contraste entre las dos correlaciones se mide aquí sobre los mismos complejos y con un
control caso por caso. Nuestra preparación del receptor es básica, así que la cifra absoluta no
es comparable con la literatura; la dirección sí, porque el control la respalda complejo a
complejo.
