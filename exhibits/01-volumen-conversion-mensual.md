# Exhibit 1 — Volumen y conversión mensual (Acto II: el tablero que ve la junta)

Fuente: `datasets-sinteticos/recomendacion-retail/recomendacion_retail.csv`
(66,184 interacciones, año 2023 completo). Cifras calculadas
directamente sobre el CSV.

## Embudo `view → cart → purchase` por mes

| Mes | Views | Carts | Purchases | Conversión (purchase/view) |
|---|---:|---:|---:|---:|
| Ene | 4,344 | 825 | 363 | 8.4% |
| Feb | 4,057 | 797 | 365 | 9.0% |
| Mar | 3,884 | 652 | 275 | 7.1% |
| Abr | 3,713 | 652 | 253 | 6.8% |
| May | 4,035 | 805 | 336 | 8.3% |
| Jun | 3,731 | 593 | 256 | 6.9% |
| Jul | 4,072 | 704 | 323 | 7.9% |
| Ago | 4,672 | 968 | 432 | 9.2% |
| Sep | 3,759 | 612 | 262 | 7.0% |
| Oct | 3,912 | 629 | 272 | 7.0% |
| **Nov** | 4,332 | 1,923 | 872 | **20.1%** |
| **Dic** | 5,068 | 2,386 | 1,050 | **20.7%** |

## Lectura para el caso

- La conversión de noviembre-diciembre (~20%) es **más del doble** que
  cualquier mes de baja temporada (~7-9%). Esto no es una mejora del
  modelo — es el patrón natural de Black Friday/Navidad: cuando el
  cliente ya quiere comprar, cualquier vitrina convierte mejor.
- El riesgo real no es que la conversión baje en alta temporada, es que
  **el motor de recomendación siga sugiriendo lo que era relevante en
  baja temporada** justo cuando el comportamiento de compra cambió por
  completo (ver Exhibit 3: 0 de los 10 productos más vistos en alta
  temporada coinciden con los 10 más vistos en baja temporada).
- Ingreso mensual (suma de `precio_final` en compras): pasó de un
  promedio de **USD 11,926/mes** en enero-octubre a **USD 25,149** en
  noviembre y **USD 32,615** en diciembre — casi un tercio del ingreso
  anual se concentra en 2 de los 12 meses. El ticket promedio, sin
  embargo, **baja** en esos meses (de ~USD 38 a ~USD 29-31) por el
  efecto de los descuentos de campaña.
- Descuento promedio aplicado: **0% de enero a octubre**, y **15.9%
  (noviembre) / 16.1% (diciembre)** — la campaña no solo cambia qué se
  compra, cambia a qué precio.
