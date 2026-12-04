# Tarea ibragim-badertdinov/claude-code-by-agents-recursive-delegation — Completada

- **Ejecución:** `20261204-000551`
- **Agente:** Claude Code `2.1.336`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-claude-code-20261204-000551-batch01`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `7XN4WD5` | Completado | 1 | 7/7 | 31/31 |  | [result.json](trials/claude-code-by-agents-recursive__7XN4WD5/result.json) · [verificador](trials/claude-code-by-agents-recursive__7XN4WD5/verifier/) |
| `C8a4MeV` | Completado | 1 | 7/7 | 31/31 |  | [result.json](trials/claude-code-by-agents-recursive__C8a4MeV/result.json) · [verificador](trials/claude-code-by-agents-recursive__C8a4MeV/verifier/) |
| `hw23YGW` | Completado | 1 | 7/7 | 31/31 |  | [result.json](trials/claude-code-by-agents-recursive__hw23YGW/result.json) · [verificador](trials/claude-code-by-agents-recursive__hw23YGW/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `7XN4WD5` | 5:51 | 3:43 | 2,356,891 | 2,289,920 | 44,000 | 2,400,891 | 2.5798150000000004 |
| `C8a4MeV` | 5:31 | 4:14 | 3,435,121 | 3,368,576 | 44,397 | 3,479,518 | 3.126937999999999 |
| `hw23YGW` | 7:36 | 5:07 | 4,343,909 | 4,267,520 | 57,873 | 4,401,782 | 3.9625299999999997 |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Costes registrados por Harbor, no reconciliados con facturación DeepSeek.

**Resultado: 3/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
