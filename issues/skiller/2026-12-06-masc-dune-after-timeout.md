# MASC: verificador abortado tras timeout

Ejecución20261206-125508;job hard12-skiller-20261206-125508-batch05. Trials3ok3Cw8 y4wmCucd:AgentTimeoutError1350s;Harbor has_valid_reward=true,reward0. Verificador: Another Dune instance is currently running. Aborting;parsed_counts vacío. No son tests ejecutados yfallidos.

Presión interna de RAM/swap observada,causalidad no confirmada. Posible proceso residual tras timeout;causa raíz no confirmada. No modificar adapter/dataset ni repetir sin autorización. Originales en jobs yselección en benchs/skiller/20261206-125508/tasks/jeong-sik__masc-13209/trials/.

## Investigación estática
Dune es el sistema de compilación/pruebas de OCaml, dependencia del proyecto MASC,no de Docker ni plugin del host. tests/run_tests.sh comienza con cd /masc && opam exec -- dune build @install;el verificador necesita el mismo árbol de build. Dos logs conservados muestran rechazo de segunda instancia,antes de tests.
Harbor trial.py usa asyncio.wait_for yconvierte TimeoutError en AgentTimeoutError sin detener explícitamente el runtime Skiller en ese bloque. adapter/skiller_agent.py lanza runtime por CLI yespera input receive --wait;no implementa limpieza/cancelación del runtime en timeout. DockerEnvironment._collect_buffered_output captura asyncio.TimeoutError,no CancelledError. Esto sustenta hipótesis de compilación del agente persistente al iniciar verificador,no prueba PID/árbol exacto. Contenedores eliminados;no es posible inspección post-mortem de procesos.
No evidencia de colisión entre trials:contenedores separados;colisión observada dentro de cada trial. RAM interna/swap pueden ralentizar compilación pero no causalidad demostrada. No se modificaron adaptador,dataset ni resultados.

## Pruebas diagnósticas autorizadas

Fecha: 2026-12-06T20:09:46.960879+00:00. No se repitieron trials del benchmark ni se modificó adaptador/dataset/puntuación.

1. Imagen original MASC swerebenchv2/jeong-sik__masc-13209:v0.1.0, digest sha256:c17ed557c192cabf3a057585f316b17427531b4e1688d02786824428b56a5652, Dune3.24.1. Contenedor aislado sin red,4CPU/8GiB. Proyecto mínimo en /tmp, no alteración del proyecto MASC.
2. Iniciado dune build con regla sleep60. Cancelado cliente docker exec del host. Procesos dentro del contenedor permanecen:PID40 dune build yPID64 sleep60, antes y después de cancelar cliente.
3. Segunda invocación de Dune devuelve código1 y exactamente Another Dune instance is currently running. Aborting...
4. Tras terminar Dune residual, compilación mínima devuelve código0 y recovered. Mecanismo reproducido y recuperación validada, sin LLM ni credenciales.
5. Prueba aislada del método real SkillerAgent.run (doble de CLI,timeout0.1s):propaga timeout y solo llama input receive --wait;no solicita stop/cancel/delete ni limpieza. Esto prueba ausencia de limpieza en ese camino,no equivale a reproducir end-to-end el runtime real.

Evidencia local:diagnostics/masc-dune-lock/probe.py,probe.json,adapter_probe.py. Contenedor diagnóstico eliminado al terminar.

### Conclusión y límites
Los dos intentos históricos 3ok3Cw8 y4wmCucd terminaron por timeout1350s y su verificador abortó por instanciaDune activa. Es un fallo operacional de aislamiento temporal/limpieza en transición agente-verificador;no demuestra fallo de los tests de sus soluciones. El mecanismo de persistencia del proceso al cancelar al cliente es reproducible. No se conserva PID histórico ni se ha probado qué proceso exacto del runtime lo lanzó.
Los directorios artifacts históricos no contienen repositorio/parche ni basesSkiller;solo estructura de logs ymanifest. Los contenedores fueron eliminados y task.toml artifacts=[]:no se pueden recuperar ni verificar exactamente esas dos soluciones con la evidencia disponible. Desconocemos si habrían aprobado. Una ejecución nueva no reconstruye la anterior y debe reportarse como diagnóstico/sustitución separada, nunca cambiar sus recompensas retrospectivamente.

## Diagnóstico adicional con DB preservada


Job diagnostic-skiller-masc-20261206-214657: dos intentos diagnósticos, fuera de puntuación histórica; modelo/límites originales. Perfil separado activa debug.log_request=true,log_override_file=true,log_streaming=true;fichero /logs/agent/llm-request.json.

Resultados: iFTcnuz reward1,28/28+4/4;EQ72J7Q timeout1350s,reward0,7/28+4/4,tests efectivos esta vez. Bases global.db extraídas de ambos contenedores detenidos,integrity_check=ok. Logs finales yrepositorios copiados localmente;contenedores retenidos detenidos,no reiniciados. Exit137 con OOMKilled=false:no demuestra OOM;no atribuir causa sin más evidencia.

Hallazgo:EQ72J7Q gastó601s+602s en dos bucles generados por el agente que consultan pgrep -f 'dune build'. El patrón coincide con el propio bash que ejecuta el bucle,por tanto el contador no tiene por qué llegar a cero aunque la compilación termine. Prueba local pgrep-self-match.txt confirma coincidencia del propio shell sin procesoDune real. Son aproximadamente20min esperando una condición mal formulada,no evidencia de bloqueoSQLite/runtime. Más tarde cambia a grep '[d]une build',espera32s ycontinúa. La base registra actividad del agente incluso después del timeoutHarbor:21:10:16 timeout,21:11:18 nueva llamadaDune,inacabada al detenerse contenedor. Confirma falta de parada del runtime al vencer plazo.

iFTcnuz: una compilación completa consumió690s(11min30),más80s/58s otras compilaciones;después finaliza y aprueba. Distinguir compilación costosa de espera defectuosa. Sin muestreoCPU contemporáneo,no se demuestra por qué esa compilación tardó690s.

Limitación de supervisión:la ejecución terminó antes de esta revisión;no se tomaron snapshots periódicos ni muestras de procesos durante ella. Se ha preservado la última versión sobrescrita del log,no sus versiones anteriores. La DB sí conserva secuencia de herramientas/mensajes y permite cronología. No afirmar captura histórica completa de requests/stream.

Evidencia local sensible/no publicar:DB,logs,repo,state,timeline-summary.json,preservation-manifest.json. No cambios del benchmark ni reemplazos.

Ruta local: diagnostics/skiller-masc-observe-20261206-214657
