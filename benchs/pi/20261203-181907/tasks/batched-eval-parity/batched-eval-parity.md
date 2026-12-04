# Tarea ibragim-badertdinov/batched-eval-parity — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch06`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `N7dbRus` | Completado | 0.0 | no informado | no informado |  | [result.json](trials/batched-eval-parity__N7dbRus/result.json) · [verificador](trials/batched-eval-parity__N7dbRus/verifier/) |
| `ReHnBWn` | Completado | 0.0 | no informado | no informado |  | [result.json](trials/batched-eval-parity__ReHnBWn/result.json) · [verificador](trials/batched-eval-parity__ReHnBWn/verifier/) |
| `XZ4pWrX` | Completado | 0.0 | no informado | no informado |  | [result.json](trials/batched-eval-parity__XZ4pWrX/result.json) · [verificador](trials/batched-eval-parity__XZ4pWrX/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `N7dbRus` | 11:21 | 8:30 | 4,216,397 | 4,168,832 | 90,834 | 4,307,231 | no informado |
| `ReHnBWn` | 4:25 | 2:28 | 287,266 | 262,272 | 25,827 | 313,093 | no informado |
| `XZ4pWrX` | 4:00 | 2:05 | 325,338 | 274,944 | 21,534 | 346,872 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 0/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
