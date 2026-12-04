# Tarea datacurve/termenv-preserve-ansi-resets — Completada

- **Ejecución:** `20261204-000551`
- **Agente:** Claude Code `2.1.336`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-claude-code-20261204-000551-batch01`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `7YFct3j` | Completado | 0 | 32/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__7YFct3j/result.json) · [verificador](trials/termenv-preserve-ansi-resets__7YFct3j/verifier/) |
| `Akm4Ewi` | Completado | 0 | 29/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__Akm4Ewi/result.json) · [verificador](trials/termenv-preserve-ansi-resets__Akm4Ewi/verifier/) |
| `azsicGF` | Completado | 1 | 35/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__azsicGF/result.json) · [verificador](trials/termenv-preserve-ansi-resets__azsicGF/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `7YFct3j` | 7:26 | 4:45 | 2,050,211 | 2,015,104 | 54,300 | 2,104,511 | 2.5405869999999995 |
| `Akm4Ewi` | 7:39 | 5:00 | 2,188,475 | 2,149,760 | 62,261 | 2,250,736 | 2.82498 |
| `azsicGF` | 8:17 | 5:54 | 3,868,513 | 3,820,800 | 65,295 | 3,933,808 | 3.78134 |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Costes registrados por Harbor, no reconciliados con facturación DeepSeek.

**Resultado: 1/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
