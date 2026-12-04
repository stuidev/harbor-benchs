# Tarea ibragim-badertdinov/agentjido__req_llm-908 — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch05b`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `3bJxBeR` | Completado | 0 | 9/17 | 385/385 |  | [result.json](trials/agentjido__req_llm-908__3bJxBeR/result.json) · [verificador](trials/agentjido__req_llm-908__3bJxBeR/verifier/) |
| `B7fYEdB` | Completado | 0 | 13/17 | 385/385 |  | [result.json](trials/agentjido__req_llm-908__B7fYEdB/result.json) · [verificador](trials/agentjido__req_llm-908__B7fYEdB/verifier/) |
| `F5RSLvH` | Completado | 0 | 12/17 | 385/385 |  | [result.json](trials/agentjido__req_llm-908__F5RSLvH/result.json) · [verificador](trials/agentjido__req_llm-908__F5RSLvH/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `3bJxBeR` | 22:31 | 20:00 | 12,071,215 | 11,913,728 | 80,972 | 12,152,187 | no informado |
| `B7fYEdB` | 21:29 | 18:58 | 11,983,565 | 11,805,824 | 66,289 | 12,049,854 | no informado |
| `F5RSLvH` | 20:47 | 18:17 | 6,296,376 | 6,194,816 | 54,737 | 6,351,113 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 0/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
