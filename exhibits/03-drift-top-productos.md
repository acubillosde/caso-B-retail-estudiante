# Exhibit 3 — La prueba directa del drift: 0 de 10 productos coinciden entre temporadas

Fuente: `recomendacion_retail.csv`. Se calculó el top-10 de productos
con más interacciones (`view`+`cart`+`purchase`) en dos ventanas:
enero-octubre ("baseline") y noviembre-diciembre ("alta temporada").

## Top-10 productos más vistos, enero-octubre (baseline)

`PROD-0167`, `PROD-0053`, `PROD-0025`, `PROD-0160`, `PROD-0072`,
`PROD-0070`, `PROD-0127`, `PROD-0048`, `PROD-0102`, `PROD-0044`

## Top-10 productos más vistos, noviembre-diciembre (alta temporada)

`PROD-0112`, `PROD-0036`, `PROD-0068`, `PROD-0074`, `PROD-0091`,
`PROD-0128`, `PROD-0140`, `PROD-0086`, `PROD-0178`, `PROD-0039`

## Overlap entre los dos top-10

**0 de 10 productos.** Ningún producto que estaba entre los más
relevantes en baja temporada sigue estándolo en alta temporada.

## Lectura para el caso

Este es el número que más debería incomodar a cualquiera que proponga
"reentrenar una vez al trimestre" sin más: un modelo de popularidad
(o cualquier modelo que dependa de qué fue relevante recientemente)
entrenado con datos de enero-octubre **recomendaría, en la ventana de
mayor ingreso del año, diez productos que ya nadie está mirando**. No
es un problema de que el modelo sea malo — es un problema de que el
mundo que el modelo aprendió ya no existe en noviembre-diciembre. Este
es el argumento cuantitativo detrás de la Estrategia C (reentrenamiento
activado por umbral de drift) frente a la Estrategia A (reentrenamiento
manual trimestral, que en el mejor de los casos actualizaría el modelo
a inicios de octubre — todavía a tiempo — pero en el peor, a mediados
de campaña).
