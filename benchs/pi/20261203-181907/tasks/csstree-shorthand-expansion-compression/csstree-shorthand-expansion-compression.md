# Tarea ibragim-badertdinov/csstree-shorthand-expansion-compression — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch02`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `8xjyPrW` | Completado | 0 | 75/79 | 16715/16715 |  | [result.json](trials/csstree-shorthand-expansion-comp__8xjyPrW/result.json) · [verificador](trials/csstree-shorthand-expansion-comp__8xjyPrW/verifier/) |
| `dmDJK6o` | Completado | 1 | 79/79 | 16715/16715 |  | [result.json](trials/csstree-shorthand-expansion-comp__dmDJK6o/result.json) · [verificador](trials/csstree-shorthand-expansion-comp__dmDJK6o/verifier/) |
| `eiY3RxM` | Completado | 1 | 79/79 | 16715/16715 |  | [result.json](trials/csstree-shorthand-expansion-comp__eiY3RxM/result.json) · [verificador](trials/csstree-shorthand-expansion-comp__eiY3RxM/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `8xjyPrW` | 7:29 | 6:00 | 3,169,472 | 3,107,840 | 57,781 | 3,227,253 | no informado |
| `dmDJK6o` | 9:15 | 7:44 | 6,185,282 | 6,081,920 | 64,706 | 6,249,988 | no informado |
| `eiY3RxM` | 9:20 | 7:50 | 4,969,287 | 4,893,440 | 66,475 | 5,035,762 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 2/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
