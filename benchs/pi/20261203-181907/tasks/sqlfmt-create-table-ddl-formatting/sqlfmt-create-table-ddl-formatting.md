# Tarea ibragim-badertdinov/sqlfmt-create-table-ddl-formatting — Completada

- **Ejecución:** `20261203-181907`
- **Agente:** Pi `1.8.0`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-pi-20261203-181907-batch06`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `SHZx6tn` | Completado | 1 | 32/32 | 1272/1272 |  | [result.json](trials/sqlfmt-create-table-ddl-formatti__SHZx6tn/result.json) · [verificador](trials/sqlfmt-create-table-ddl-formatti__SHZx6tn/verifier/) |
| `hh92XrP` | Completado | 1 | 32/32 | 1272/1272 |  | [result.json](trials/sqlfmt-create-table-ddl-formatti__hh92XrP/result.json) · [verificador](trials/sqlfmt-create-table-ddl-formatti__hh92XrP/verifier/) |
| `yQRi6ZM` | Completado | 1 | 32/32 | 1272/1272 |  | [result.json](trials/sqlfmt-create-table-ddl-formatti__yQRi6ZM/result.json) · [verificador](trials/sqlfmt-create-table-ddl-formatti__yQRi6ZM/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `SHZx6tn` | 11:35 | 9:13 | 5,025,399 | 4,956,160 | 57,589 | 5,082,988 | no informado |
| `hh92XrP` | 13:46 | 11:17 | 6,209,897 | 6,115,712 | 80,741 | 6,290,638 | no informado |
| `yQRi6ZM` | 15:08 | 12:38 | 7,265,342 | 7,192,192 | 79,770 | 7,345,112 | no informado |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Harbor no informa coste (no equivale a cero). La atribución de facturación externa histórica se describe en [bench.md](../../bench.md); no se ha vuelto a verificar en esta migración.

**Resultado: 3/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.
