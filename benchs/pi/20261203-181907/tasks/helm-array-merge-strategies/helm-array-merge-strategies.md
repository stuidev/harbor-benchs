# Tarea ibragim-badertdinov/helm-array-merge-strategies — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch04`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `QAEmxoP` | Completado | 1 | 47/47 | 12/12 |  | [result.json](trials/helm-array-merge-strategies__QAEmxoP/result.json) · [verificador](trials/helm-array-merge-strategies__QAEmxoP/verifier/) |
| `ovxBZDT` | Completado | 1 | 47/47 | 12/12 |  | [result.json](trials/helm-array-merge-strategies__ovxBZDT/result.json) · [verificador](trials/helm-array-merge-strategies__ovxBZDT/verifier/) |
| `q7HP4mP` | Completado | 1 | 47/47 | 12/12 |  | [result.json](trials/helm-array-merge-strategies__q7HP4mP/result.json) · [verificador](trials/helm-array-merge-strategies__q7HP4mP/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `QAEmxoP` | 19:34 | 14:29 | 4,957,188 | 4,893,568 | 67,390 | 5,024,578 | no informado |
| `ovxBZDT` | 16:42 | 11:44 | 4,045,452 | 3,976,448 | 56,419 | 4,101,871 | no informado |
| `q7HP4mP` | 20:58 | 16:23 | 7,953,512 | 7,862,400 | 74,159 | 8,027,671 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 3/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
