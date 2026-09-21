# Kivo — Una historia de gustos, temporadas y la intuición que ya no basta

Caso narrativo extendido con dinámicas organizacionales y decisiones basadas en datos

*Caso B del curso · Sector: retail / e-commerce, motor de recomendación de productos*

> **Exhibits de este caso:** las cifras del Acto II y del plan analítico
> están extraídas directamente de
> `datasets-sinteticos/recomendacion-retail/recomendacion_retail.csv`
> y documentadas en `exhibits/01-volumen-conversion-mensual.md`,
> `exhibits/02-cambio-categoria-temporada.md`,
> `exhibits/03-drift-top-productos.md` y `exhibits/04-segmento-usuario.md`.

---

## Acto I — El origen: una promesa

Isabela Franco compró y vendió moda en línea durante seis años antes de
unirse a Kivo como Gerente de Producto, convencida de que la mayoría de
las tiendas trataban la recomendación como una casilla técnica más, no
como el corazón de la experiencia de compra. Andrés Bermúdez, Data
Scientist Lead, llegó de una empresa de streaming donde había visto de
cerca cuánto se degrada un modelo de recomendación cuando nadie vigila
que el mundo cambió. Juntos lanzaron el motor de recomendación de Kivo
en 2022 con una promesa simple: *«Cada cliente ve la vitrina que un
buen vendedor le mostraría — todos los días del año, no solo cuando
alguien se acuerda de actualizar el modelo»*.

En el primer año, con un catálogo pequeño y un solo pico estacional
relevante (Navidad), un modelo entrenado una vez al trimestre bastó. En
el segundo año, con doce meses de datos completos ya acumulados
(Exhibit 1), quedó claro que Kivo no tenía uno ni dos picos
estacionales — tenía un calendario entero de picos y valles, categoría
por categoría, y un solo modelo "genérico" no podía seguirle el paso a
todos. «El catálogo no cambió tanto», le dijo Andrés a Isabela en la
revisión de fin de año, «pero lo que la gente quiere comprar cambia
cada seis semanas, y nuestro modelo lo aprende cada tres meses. Vamos
un trimestre atrás, todo el tiempo».

### Escena 1 — El correo que detona el trimestre

**Asunto: «Postmortem Black Friday + Comité de gastos: congelar toda
inversión no esencial en Q1»**

El correo llegó el 3 de enero, con dos temas que Isabela hubiera
preferido discutir por separado. El primero era el postmortem de Andrés
sobre el rendimiento del motor durante noviembre-diciembre: al comparar
el top-10 de productos que el modelo consideraba relevantes (entrenado
con datos de enero-octubre) contra lo que realmente se vendió en
noviembre-diciembre, **el resultado fue cero coincidencias** (Exhibit
3). El motor había pasado la ventana de mayor ingreso del año —casi un
tercio del total anual en solo dos meses (Exhibit 1)— recomendando
productos que ya nadie miraba. El segundo tema, en el mismo hilo, era
un memo de Finanzas: la junta pedía reducir el gasto operativo de
tecnología un 15% en el primer trimestre, "dado que el año cerró bien y
hay que proteger el margen". Isabela llamó a Andrés antes de responder.
«¿Necesitas más presupuesto justo cuando piden recortarlo?». Andrés no
lo suavizó: «Necesito que el modelo se actualice más seguido que una
vez al trimestre, o vamos a repetir este postmortem cada campaña. Eso
cuesta más cómputo, no menos».

## Acto II — El tablero político: métricas, egos y realidades

Sala de planeación de Q1, 8:00 a.m. Isabela y Comercial/Categoría a un
lado; Andrés y el equipo de Datos al otro; al fondo, Felipe Rincón, CFO
de Kivo, con la hoja de recorte de gastos ya circulada antes de la
reunión.

El tablero — reproducido en `exhibits/01-volumen-conversion-mensual.md`
y `exhibits/02-cambio-categoria-temporada.md` — mostraba: conversión de
noviembre-diciembre más del doble que cualquier mes de baja temporada
(20% vs. 7-9%); participación de `electronica` en las compras subiendo
+5 puntos en alta temporada mientras `belleza` y `hogar` caían; y el
dato que ya todos habían leído en el correo de la mañana: 0 de 10
productos coincidentes entre lo que el modelo consideraba "top" y lo
que realmente se vendió en la campaña.

— «Nos traen un problema técnico en el peor momento para pedir más
presupuesto», dijo Felipe. — «Les traigo evidencia de que no
actualizar el modelo nos costó relevancia en los dos meses que más
ingreso generan», respondió Andrés. Un representante de Categoría
añadió: «Y si el modelo se reentrena solo, todo el tiempo, ¿quién
revisa que no empiece a recomendar cosas raras sin que nadie se dé
cuenta?». Isabela cerró la ronda: «Decisión el viernes. Y no me
sirve una solución que cueste lo mismo que todo lo demás que la junta
nos está pidiendo recortar».

### Competidores (y por qué duelen)

**ShopWave** — marketplace grande con algoritmo de recomendación
propietario y equipo de datos varias veces más grande que el de Kivo.
Le duele porque compite por el mismo tráfico con una escala de cómputo
que Kivo no puede igualar, solo puede tratar de igualar en velocidad de
reacción a la temporada.

**Atelier Local** — boutique de curaduría 100% humana con una
comunidad fiel. Le duele porque cuando el motor de Kivo recomienda algo
visiblemente desactualizado, los clientes más leales comentan en redes
que "antes Kivo entendía mejor qué temporada era".

**PopuList** — widget gratuito de tendencias genéricas que cualquier
tienda pequeña puede insertar. Le duele porque baja el costo de entrada
de la personalización básica — la pregunta que empieza a hacerse la
junta es si vale la pena mantener un equipo de datos propio si un
widget gratuito hace algo "parecido".

Kivo no podía competir en presupuesto de cómputo con ShopWave, pero sí
en **velocidad de adaptación a la estacionalidad real de su propio
catálogo** — si lograba resolver el problema de fondo sin que pareciera
una excusa para gastar más.

## Acto III — Dos caminos, dos roles (el estudiante decide)

Este caso te invita a vivir la historia desde dos perspectivas
simultáneas que chocan y se complementan.

**Rol A — Gerente de Producto (Isabela):** debes recuperar la
relevancia del motor de recomendación en la próxima ventana estacional,
justificar cualquier inversión frente a un mandato de recorte de gastos
vigente, y decidir qué tan rápido la organización está dispuesta a
automatizar una decisión que hoy revisa un humano cada trimestre.

**Rol B — Data Scientist Lead (Andrés):** debes construir, en dos
sprints, evidencia de que el reentrenamiento más frecuente mejora la
relevancia sin disparar el costo de cómputo sin control, definir una
métrica de drift que dispare una alerta antes de la próxima campaña —no
después, como en el postmortem—, y evitar que el modelo use el evento
que intenta predecir como si fuera una señal de entrada.

### La fricción sana (y necesaria) entre Producto y Datos

Felipe (CFO) quiere que cualquier solución respete el recorte de gastos
de Q1, y sospecha que "reentrenamiento continuo" es una forma elegante
de pedir más cómputo sin límite. Andrés quiere que el sistema deje de
depender de que alguien se acuerde de reentrenar cada tres meses.
Comercial/Categoría pesa en esta fricción más que Legal: temen que un
pipeline automatizado tome decisiones de qué mostrar sin que ellos
puedan intervenir a tiempo en una campaña. Legal aparece poco — su
único interés real es que la personalización no cruce la línea de lo
que un usuario consideraría vigilancia invasiva. La junta quiere una
frase simple: *«¿Por qué esto no nos va a volver a pasar en la próxima
campaña, y cuánto cuesta evitarlo?»*

## Acto IV — El catálogo también tiene memoria: contexto y sesgo

El historial de interacciones contaba una historia que la intuición de
producto de Isabela no veía tan fácil. Las categorías estacionales
—como `utiles_escolares`, con picos reales en enero y agosto (Exhibit 2
y datos de estacionalidad del dataset)— pierden participación relativa
justo en la ventana de noviembre-diciembre, no porque dejen de
importar, sino porque el motor, entrenado con una ventana fija, no
distingue "esto ya no es tendencia" de "esto nunca fue tendencia".
Además, los usuarios `nuevo` (20% de la actividad) convierten casi
igual que los `recurrente` y `vip` (Exhibit 4: 9.7% vs. 10.2-10.4%) —
pero el sistema **sabe mucho menos de ellos**, porque cualquier modelo
que dependa de historial acumulado privilegia estructuralmente a quien
ya tiene historial, no a quien de verdad va a comprar.

«Reentrenemos más seguido, sí», dijo Isabela cuando Andrés le mostró el
Exhibit 3, «pero recordemos que "más seguido" no es lo mismo que
"mejor" — si solo perseguimos lo último que fue popular, vamos a seguir
sin darle una oportunidad real a un cliente nuevo o a una categoría que
apenas está por entrar en su temporada».

## Acto V — Tres estrategias y sus consecuencias internas

El memo de alternativas, con copia a Felipe para su revisión de
presupuesto, llegó el jueves. Elegir no era solo un ejercicio técnico:
tocaba cuánto cómputo se podía justificar en un trimestre de recorte, y
qué tan rápido Categoría podía confiar en un sistema que decide sin
supervisión humana constante.

**A) Reglas de negocio + modelo simple, reentrenamiento manual
trimestral**
Popularidad ajustada por categoría y estacionalidad conocida (picos de
`utiles_escolares` en enero/agosto, `electronica` en noviembre, etc.),
reentrenada a mano cada tres meses por el equipo de Datos.
*Entrega:* vitrina explicable, con reglas que Categoría puede auditar
producto por producto.
*Implicación organizacional:* costo de cómputo mínimo, encaja sin
fricción en el recorte de Q1; el riesgo es el que ya se materializó en
el postmortem — llega tarde a cambios que ocurren en ventanas de 6-8
semanas.

**B) Pipeline de reentrenamiento continuo automatizado**
Reentrenamiento programado (diario o semanal) sin intervención humana,
con validación automática de métricas antes de cada actualización de
la vitrina.
*Entrega:* el motor nunca queda más de unos días desactualizado
respecto al comportamiento real de compra.
*Implicación organizacional:* mayor costo de cómputo sostenido —
exactamente lo que Felipe cuestiona en un trimestre de recorte de
gastos—, y mayor esfuerzo de MLOps (orquestación, monitoreo de cada
corrida, alertas si una actualización automática degrada la calidad en
vez de mejorarla).

**C) Híbrido: reentrenamiento activado por umbral de drift detectado**
El modelo se reentrena solo cuando una métrica de estabilidad (p. ej.
cambio en la distribución de categorías más vendidas, o caída en el
overlap del top-N recomendado frente al top-N real de la semana)
cruza un umbral definido — ni fijo cada tres meses, ni continuo sin
condición.
*Entrega:* frecuencia de reentrenamiento que sigue el ritmo real del
negocio, no un calendario arbitrario ni un gasto de cómputo constante.
*Implicación organizacional:* exige definir y mantener una métrica de
drift confiable (mayor esfuerzo inicial de diseño que la Estrategia A),
pero el costo de cómputo es proporcional a cuánto está cambiando el
comportamiento real — más fácil de defender ante Finanzas que un
pipeline que corre todos los días "por si acaso".

## Dinámicas organizacionales: roles, incentivos y RACI

El boceto acordado para el piloto de 90 días, empezando por la próxima
ventana estacional (vuelta al cole, agosto):

| Rol | Dueño de qué |
|---|---|
| Isabela — Gerente de Producto | Dueña del resultado de negocio: relevancia de la vitrina y conversión en campaña. |
| Andrés — Data Scientist Lead | Dueño del método: validación, métrica de drift, prevención de leakage. |
| Comercial/Categoría | Dueño de la adopción: confianza en que el sistema no recomienda "cosas raras" sin supervisión. |
| Felipe — CFO | Dueño del presupuesto de cómputo y el ROI del pipeline frente al costo de inacción (Exhibit 3). |
| Legal | Dueño de los límites de uso de datos de comportamiento (privacidad, consentimiento). |

**RACI del piloto (resumen):**

| Actividad | Responsable (R) | Aprobador (A) | Consultado (C) | Informado (I) |
|---|---|---|---|---|
| Recomendar estrategia A/B/C | Andrés (Datos) | Isabela (Producto) | Felipe, Categoría | Legal |
| Definir umbral de drift que dispara reentreno | Andrés | Isabela | Felipe | Categoría |
| Aprobar presupuesto de cómputo del pipeline | Felipe (CFO) | Felipe | Andrés, Isabela | Junta |
| Monitoreo y ajuste de umbral | Andrés | Isabela | Felipe | Categoría |

A diferencia de un caso de banca, aquí el CFO participa como
**Aprobador** directo del presupuesto del pipeline técnico — el recorte
de gastos convierte una decisión que en otro trimestre sería solo de
Producto y Datos en una decisión que Finanzas debe firmar.

## Cultura: seguridad psicológica y retro semanal de campaña

Isabela instauró una regla desde el postmortem de enero: *«El
postmortem de Black Friday no busca de quién fue la culpa de no
reentrenar a tiempo — busca qué umbral necesitábamos tener definido
antes de la campaña, no después»*. A diferencia de un comité formal
mensual, Kivo sostiene una **retro semanal de campaña**, los lunes,
donde Datos, Producto y Categoría revisan juntos la métrica de drift de
la semana anterior — tono ágil, cadencia rápida, con una revisión
extendida obligatoria en las dos semanas previas a cada ventana
estacional conocida.

## Microescenas: correos, chats y notas internas

— **Correo de Felipe (CFO):** «Si el pipeline automatizado cuesta USD
1,200/mes en cómputo adicional y evita perder la relevancia que nos
costó ~USD 15,000 en ingreso potencial este Black Friday, el ROI es
claro — pero necesito ver ese cálculo con números reales antes de
aprobarlo, no solo la intuición de que "vale la pena"».

— **Chat de Categoría:** «La vitrina de electrónica llevaba tres días
mostrando productos de la campaña pasada. Si el reentrenamiento va a
ser automático, necesito un botón de pausa que yo pueda usar en medio
de una campaña activa, no solo un dashboard para mirar después».

— **Nota de Legal:** «Confirmar que la frecuencia de reentrenamiento
no implica usar datos de navegación más allá del consentimiento
aceptado en el checkout, sin importar qué tan seguido se actualice el
modelo».

— **Reseña pública de un cliente (voz externa):** *"Compré unos
audífonos en Black Friday y todavía, en enero, Kivo me sigue mostrando
'ofertas de temporada' que ya no existen."* — citado en la retro de
enero como evidencia de percepción, no solo de métricas internas.

## Plan analítico técnico (rol de Datos): dos sprints

**Sprint 1 (2 semanas): diagnóstico del drift + baseline de bajo costo**
- *EDA:* embudo `view → cart → purchase` por mes (Exhibit 1);
  participación de cada `categoria` en compras, baja vs. alta temporada
  (Exhibit 2); overlap del top-N de productos entre ventanas de tiempo
  (Exhibit 3) como métrica exploratoria de drift.
- *Features:* popularidad ajustada por categoría y ventana temporal
  reciente (no todo el histórico con el mismo peso); actividad por
  ventana de 7/30 días por usuario.
- *Modelo:* reglas de popularidad ajustada como baseline (Estrategia
  A), reentrenado manualmente para esta iteración.
- *Métrica de drift propuesta:* overlap del top-N recomendado semana a
  semana frente al top-N real de ventas — el mismo cálculo del Exhibit
  3, pero corriendo de forma continua en vez de solo en el postmortem.
- *Entrega:* reporte de conversión incremental frente a un control sin
  personalizar + primera versión del panel de drift.

**Sprint 2 (3 semanas): umbral de reentrenamiento y costo del pipeline**
- *Modelo:* collaborative filtering / embeddings usuario-producto sobre
  el historial completo, comparado contra el baseline de Sprint 1.
- *Política anti-leakage:* nunca usar el evento de compra actual (o del
  mismo día) como feature de entrada del modelo que predice ese mismo
  evento — solo historial hasta el día anterior.
- *Definición del umbral de drift (Estrategia C):* fijar, con
  evidencia del Sprint 1, el nivel de caída de overlap top-N o de
  cambio en la distribución de categorías (Exhibit 2) que dispara un
  reentrenamiento automático, y estimar cuántas veces al año ese umbral
  se habría cruzado con los datos de 2023.
- *Costo del pipeline:* comparar el costo de cómputo estimado de la
  Estrategia B (reentrenamiento continuo) contra la Estrategia C
  (activado por umbral), usando la frecuencia de disparo estimada del
  punto anterior.
- *Entrega:* tablero técnico (overlap top-N, conversión incremental,
  costo estimado por estrategia) + runbook de reentrenamiento con
  umbral y responsable de aprobación.

## Tu decisión (doble): negocio y técnica

**Como Gerente de Producto:** elige la estrategia A/B/C, define en qué
categorías o ventanas estacionales se activa primero el reentrenamiento
más frecuente, y redacta el mensaje que Categoría necesita para
confiar en un sistema que se actualiza sin revisión manual constante.

**Como Data Scientist Lead:** selecciona el baseline frente al modelo
avanzado según la evidencia del Sprint 1, fija el umbral de drift que
dispara un reentrenamiento automático, y define quién debe aprobar ese
reentrenamiento antes de que la vitrina cambie en producción.

## Epílogo — dos futuros probables

**A) Convergencia:** la estrategia híbrida activada por umbral detecta
el cambio de temporada de vuelta al cole con dos semanas de
anticipación, evitando el problema del Black Friday anterior; el costo
de cómputo se mantiene dentro del recorte de Q1 porque el
reentrenamiento solo se dispara cuando realmente hace falta; Felipe
presenta el caso a la junta como ejemplo de eficiencia, no de gasto.

**B) Disonancia:** el pipeline de reentrenamiento continuo (Estrategia
B) mejora la relevancia medida de forma clara en las pruebas de Andrés
— pero el costo de cómputo sostenido choca de frente con el mandato de
recorte de gastos, y Felipe lo bloquea antes de escalar a producción
completa. Se activa la Estrategia C como punto intermedio, y se
redefine el RACI para que Finanzas apruebe el umbral de drift desde su
diseño, no solo el gasto ya ejecutado.

## Material para clase (trabajo en equipo)

**Equipo 1 (Producto/Categoría):** redacta el mensaje que Isabela
presenta a Categoría justificando la estrategia elegida y el plan de
activación para la próxima ventana estacional.

**Equipo 2 (Datos):** presenta el EDA de estacionalidad (Exhibits 1 y
2), el baseline y el análisis de overlap top-N como métrica de drift
(Exhibit 3).

**Equipo 3 (Finanzas):** construye la sensibilidad de costo de cómputo
frente a distintas frecuencias de reentrenamiento (trimestral, por
umbral, continuo).

**Equipo 4 (Legal/Marca):** define los límites de uso de datos de
comportamiento y el tono de las razones mostradas al cliente.

## Guía de evaluación

1. Coherencia entre la decisión de negocio (estrategia elegida,
   ventanas de activación) y la evidencia técnica que la respalda,
   citando los exhibits correspondientes.
2. Manejo del riesgo (leakage del evento actual, sesgo hacia usuarios
   con más historial) y claridad del criterio de drift propuesto.
3. Diseño del piloto: métrica de drift, costo de cómputo estimado por
   estrategia, y criterio explícito de cuándo reentrenar.
4. Narrativa: ¿puede un cliente entender, en una frase, por qué se le
   recomienda esto — incluso en plena campaña?
