# Tarea ibragim-badertdinov/claude-code-by-agents-recursive-delegation — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch01`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `B44iRmC` | Completado | 1 | 7/7 | 31/31 |  | [result.json](trials/claude-code-by-agents-recursive__B44iRmC/result.json) · [verificador](trials/claude-code-by-agents-recursive__B44iRmC/verifier/) |
| `Hw4Bg4F` | Completado | 1 | 7/7 | 31/31 |  | [result.json](trials/claude-code-by-agents-recursive__Hw4Bg4F/result.json) · [verificador](trials/claude-code-by-agents-recursive__Hw4Bg4F/verifier/) |
| `kuogCTT` | Completado | 1 | 7/7 | 31/31 |  | [result.json](trials/claude-code-by-agents-recursive__kuogCTT/result.json) · [verificador](trials/claude-code-by-agents-recursive__kuogCTT/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `B44iRmC` | 6:07 | 4:38 | 1,855,837 | 1,789,056 | 36,342 | 1,892,179 | no informado |
| `Hw4Bg4F` | 6:07 | 3:59 | 1,951,857 | 1,901,312 | 39,799 | 1,991,656 | no informado |
| `kuogCTT` | 5:44 | 4:15 | 2,463,792 | 2,404,992 | 43,042 | 2,506,834 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 3/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
