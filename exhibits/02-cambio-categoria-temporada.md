# Exhibit 2 — Cambio en la participación de categorías: baja vs. alta temporada

Fuente: `recomendacion_retail.csv`, solo eventos `purchase`. Compara la
participación de cada categoría en las compras de enero-octubre
("baseline") contra noviembre-diciembre ("alta temporada").

| Categoría | % compras ene-oct | % compras nov-dic | Cambio (pp) |
|---|---:|---:|---:|
| `electronica` | 14.2% | 19.1% | **+5.0** |
| `moda` | 17.9% | 20.0% | +2.1 |
| `libros` | 6.5% | 7.0% | +0.5 |
| `juguetes` | 10.1% | 10.2% | +0.1 |
| `mascotas` | 3.6% | 3.2% | −0.5 |
| `supermercado` | 11.5% | 10.9% | −0.6 |
| `deportes` | 9.2% | 8.4% | −0.8 |
| `utiles_escolares` | 5.2% | 3.6% | −1.6 |
| `hogar` | 11.9% | 9.8% | −2.1 |
| `belleza` | 9.9% | 7.8% | **−2.2** |

## Lectura para el caso

- `electronica` gana +5 puntos de participación en alta temporada
  (Black Friday clásico); `belleza` y `hogar` pierden terreno relativo
  aunque el volumen absoluto de la tienda sube en esos meses.
- Un motor de recomendación que aprende "qué se vende" solo con datos
  de enero-octubre va a seguir empujando `belleza` y `hogar` con el
  mismo peso relativo justo cuando el cliente está buscando
  `electronica` — el motor no está "equivocado" en general, está
  **desactualizado en el momento exacto que más ingresos genera**.
- Esto es la base cuantitativa de por qué "reentrenar una vez al
  trimestre, de forma manual" (Estrategia A) puede llegar
  sistemáticamente tarde a la ventana de 6-8 semanas donde se concentra
  un tercio del ingreso anual.
