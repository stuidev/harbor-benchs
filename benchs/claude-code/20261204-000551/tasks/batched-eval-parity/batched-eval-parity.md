# Tarea ibragim-badertdinov/batched-eval-parity — Completada

- **Ejecución:** `20261204-000551`
- **Agente:** Claude Code `2.1.336`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-claude-code-20261204-000551-batch06`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `Ebitqyw` | Completado | 0.0 | no informado | no informado |  | [result.json](trials/batched-eval-parity__Ebitqyw/result.json) · [verificador](trials/batched-eval-parity__Ebitqyw/verifier/) |
| `WM7jz8K` | Completado | 1.0 | no informado | no informado |  | [result.json](trials/batched-eval-parity__WM7jz8K/result.json) · [verificador](trials/batched-eval-parity__WM7jz8K/verifier/) |
| `paCAzSu` | Completado | 1.0 | no informado | no informado |  | [result.json](trials/batched-eval-parity__paCAzSu/result.json) · [verificador](trials/batched-eval-parity__paCAzSu/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `Ebitqyw` | 21:32 | 14:32 | 9,556,018 | 9,478,144 | 145,113 | 9,701,131 | 8.756267000000001 |
| `WM7jz8K` | 25:33 | 17:50 | 8,949,179 | 8,876,672 | 142,147 | 9,091,326 | 8.354546 |
| `paCAzSu` | 23:47 | 16:49 | 17,472,692 | 17,386,880 | 166,715 | 17,639,407 | 13.290375000000004 |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Costes registrados por Harbor, no reconciliados con facturación DeepSeek.

**Resultado: 2/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
