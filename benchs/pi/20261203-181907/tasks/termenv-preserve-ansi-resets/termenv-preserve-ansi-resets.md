# Tarea datacurve/termenv-preserve-ansi-resets — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch01`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `FiCdnEQ` | Completado | 0 | 34/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__FiCdnEQ/result.json) · [verificador](trials/termenv-preserve-ansi-resets__FiCdnEQ/verifier/) |
| `GKGHTVw` | Completado | 0 | 32/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__GKGHTVw/result.json) · [verificador](trials/termenv-preserve-ansi-resets__GKGHTVw/verifier/) |
| `HFot7iC` | Completado | 0 | 30/35 | 87/87 |  | [result.json](trials/termenv-preserve-ansi-resets__HFot7iC/result.json) · [verificador](trials/termenv-preserve-ansi-resets__HFot7iC/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `FiCdnEQ` | 8:32 | 6:58 | 1,927,518 | 1,897,600 | 64,024 | 1,991,542 | no informado |
| `GKGHTVw` | 8:47 | 7:09 | 2,096,307 | 2,065,920 | 69,696 | 2,166,003 | no informado |
| `HFot7iC` | 8:32 | 6:47 | 2,980,290 | 2,920,448 | 67,457 | 3,047,747 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 0/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
