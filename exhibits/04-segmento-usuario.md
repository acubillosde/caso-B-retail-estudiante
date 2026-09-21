# Exhibit 4 — Segmento de usuario: volumen de datos disponible vs. conversión real

Fuente: `recomendacion_retail.csv` + `catalogo_usuarios.csv`.

| `segmento_usuario` | % de interacciones totales | % de compras totales | Conversión (purchase/view) |
|---|---:|---:|---:|
| `nuevo` | 20.2% | 19.3% | 9.7% |
| `recurrente` | 44.8% | 45.7% | 10.4% |
| `vip` | 35.0% | 35.1% | 10.2% |

## Lectura para el caso

- La conversión real de los usuarios `nuevo` (9.7%) es **casi idéntica**
  a la de `recurrente` (10.4%) y `vip` (10.2%) — es decir, un cliente
  nuevo no es intrínsecamente "peor" cliente.
- Pero un usuario `nuevo` tiene, por definición, mucho menos historial
  de interacciones para que un modelo de afinidad (collaborative
  filtering) aprenda su gusto — el problema no es que compren distinto,
  es que el sistema **sabe menos de ellos** en el momento de
  recomendar.
- Esto importa para el Acto IV: un motor de recomendación que depende
  fuertemente del historial acumulado va a servir mejor a
  `recurrente`/`vip` no porque el negocio lo decida así, sino porque
  los datos históricos privilegian a quien ya tiene historial — un
  sesgo estructural, no una decisión de producto.
