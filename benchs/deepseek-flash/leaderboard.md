# Hard12 — DeepSeek Flash

Hard12 **v1.0.3**; Harbor **0.27.0**. Modelo seleccionado: `deepseek-flash` / `deepseek/deepseek-flash`, proveedor DeepSeek. Los identificadores y configuraciones efectivos se documentan en cada ejecución.

## Clasificación

Orden: aprobados sobre 36 resultados registrados por Harbor. No incluye calentamientos, pruebas parciales ni diagnósticos.

| Harness | Versión | Ejecución | Aprobados | Porcentaje | Límite agente |
|---|---|---|---:|---:|---|
| claude-code | 2.1.336 | [20261204-000551](claude-code/20261204-000551/bench.md) | 26.0/36 | 72.2 % | ×0,25 |
| opencode | 1.19.6 | [20261206-154006](opencode/20261206-154006/bench.md) | 23.0/36 | 63.9 % | ×0,25 |
| skiller | 0.1.0b58 | [20261206-125508](skiller/20261206-125508/bench.md) | 19.0/36 | 52.8 % | ×0,25 |
| pi | 1.8.0 | [20261203-181907](pi/20261203-181907/bench.md) | 17.0/36 | 47.2 % | ×0,25 |

## Resultados por tarea

| Tarea | Skiller | Pi | Claude Code | OpenCode |
|---|---:|---:|---:|---:|
| agentjido__req_llm-908 | 0/3 | 0/3 | 0/3 | 0/3 |
| batched-eval-parity | 1.0/3 | 0.0/3 | 2.0/3 | 2.0/3 |
| claude-code-by-agents-recursive-delegation | 3/3 | 3/3 | 3/3 | 3/3 |
| csstree-shorthand-expansion-compression | 1/3 | 2/3 | 3/3 | 3/3 |
| happy-dom-deterministic-intersectionobserver | 2/3 | 3/3 | 3/3 | 3/3 |
| helm-array-merge-strategies | 3/3 | 3/3 | 3/3 | 3/3 |
| instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84 | 3.0/3 | 0.0/3 | 2.0/3 | 1.0/3 |
| jeong-sik__masc-13209 | 1/3 | 2/3 | 3/3 | 2/3 |
| marimo-team__marimo-9754-noleak | 0.0/3 | 1.0/3 | 1.0/3 | 1.0/3 |
| react-lead-form | 2.0/3 | 0.0/3 | 2.0/3 | 3.0/3 |
| sqlfmt-create-table-ddl-formatting | 3/3 | 3/3 | 3/3 | 2/3 |
| termenv-preserve-ansi-resets | 0/3 | 0/3 | 1/3 | 0/3 |

## Comparabilidad e incidencias

- Tres trials independientes por tarea; no se sustituyen ceros por mejores intentos posteriores.
- MASC: dos ceros de Skiller, uno de Pi y uno de OpenCode corresponden a verificadores bloqueados por Dune, sin tests efectivos. Se mantienen los resultados registrados, no se presentan como tests fallidos.
- Pi y OpenCode usaron correcciones de instalación NVM; Claude Code tuvo reemplazos de instalación en Navidrome. Los fallos originales y reemplazos permanecen en sus informes.
- Concurrencia máxima: seis trials para Skiller/Pi/Claude Code y nueve para OpenCode. Instrucciones, adaptadores y esfuerzo efectivo pueden diferir; consultar las configuraciones enlazadas.
- Calentamientos y diagnósticos se conservan únicamente como información local; sus referencias históricas no forman parte del contenido publicable ni del cómputo.
