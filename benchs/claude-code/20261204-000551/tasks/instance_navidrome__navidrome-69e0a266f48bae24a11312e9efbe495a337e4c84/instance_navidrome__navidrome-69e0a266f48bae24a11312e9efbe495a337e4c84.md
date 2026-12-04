# Tarea ibragim-badertdinov/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 — Completada

- **Ejecución:** `20261204-000551`
- **Agente:** Claude Code `2.1.336`
- **Modelo y proveedor:** `deepseek-flash`, DeepSeek
- **Trials previstos:** 3
- **Resultados válidos:** 3/3
- **Jobs originales:**
  - `hard12-claude-code-20261204-000551-batch03`
  - `hard12-claude-code-20261204-000551-navidrome-replacement-012016`

| Trial | Estado | Recompensa | Tests funcionales | Tests regresión | Excepción | Evidencia |
|---|---|---:|---|---|---|---|
| `K8GRvBV` | Error de instalación; excluido | no disponible | no informado | no informado | NetworkConnectionError | [result.json](trials/instance_navidrome__navidrome-69__K8GRvBV/result.json) · [excepción](trials/instance_navidrome__navidrome-69__K8GRvBV/exception.txt) |
| `vGXikrq` | Error de instalación; excluido | no disponible | no informado | no informado | NetworkConnectionError | [result.json](trials/instance_navidrome__navidrome-69__vGXikrq/result.json) · [excepción](trials/instance_navidrome__navidrome-69__vGXikrq/exception.txt) |
| `y9dYKtB` | Error de instalación; excluido | no disponible | no informado | no informado | NetworkConnectionError | [result.json](trials/instance_navidrome__navidrome-69__y9dYKtB/result.json) · [excepción](trials/instance_navidrome__navidrome-69__y9dYKtB/exception.txt) |
| `2QwSsAt` | Completado; reemplazo autorizado | 1.0 | no informado | no informado |  | [result.json](trials/instance_navidrome__navidrome-69__2QwSsAt/result.json) · [verificador](trials/instance_navidrome__navidrome-69__2QwSsAt/verifier/) |
| `DmbKzPE` | Completado; reemplazo autorizado | 1.0 | no informado | no informado |  | [result.json](trials/instance_navidrome__navidrome-69__DmbKzPE/result.json) · [verificador](trials/instance_navidrome__navidrome-69__DmbKzPE/verifier/) |
| `QG4ujsc` | Completado; reemplazo autorizado | 0.0 | no informado | no informado |  | [result.json](trials/instance_navidrome__navidrome-69__QG4ujsc/result.json) · [verificador](trials/instance_navidrome__navidrome-69__QG4ujsc/verifier/) |

## Uso

| Trial | Tiempo total | Tiempo agente | Tokens entrada | Tokens caché | Tokens salida | Tokens totales | Coste Harbor (USD) |
|---|---|---|---:|---:|---:|---:|---:|
| `K8GRvBV` | 2:47 | no informado | no informado | no informado | no informado | no informado | no informado |
| `vGXikrq` | 2:47 | no informado | no informado | no informado | no informado | no informado | no informado |
| `y9dYKtB` | 2:47 | no informado | no informado | no informado | no informado | no informado | no informado |
| `2QwSsAt` | 5:50 | 3:53 | 950,341 | 915,072 | 11,266 | 961,607 | 0.9155309999999999 |
| `DmbKzPE` | 6:26 | 4:50 | 1,109,397 | 1,070,080 | 22,454 | 1,131,851 | 1.292975 |
| `QG4ujsc` | 5:28 | 3:33 | 663,024 | 630,400 | 10,476 | 673,500 | 0.7402200000000001 |

Tiempo total = `finished_at - started_at`, redondeado al segundo. Tokens totales = entrada + salida; la caché ya está incluida en entrada. Costes registrados por Harbor, no reconciliados con facturación DeepSeek.

**Resultado: 2/3 aprobados.**

Los nombres completos de trial se conservan en los enlaces y en los JSON. `config.job_id` conserva el UUID original del job; `id` conserva el UUID del trial. Las rutas `trial_uri` corresponden al equipo original y no se han reescrito.

Tres errores originales sin recompensa no cuentan como resultados ni como recompensa 0. El usuario autorizó tres reemplazos el 2026-12-04T01:20:37.898734+00:00 según el histórico. El diagnóstico install_only y el calentamiento están excluidos.

[Incidente Navidrome](../../../../../issues/claude-code/2026-12-04-claude-code-navidrome-install-network.md).
