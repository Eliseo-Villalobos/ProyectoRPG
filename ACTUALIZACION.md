# Integración de la historia ampliada

Se revisó el repositorio indicado por el usuario y el documento
`C:/Users/sh240/Downloads/CONTEXTO_PROYECTO.md` como contexto de la actualización.
Los pendientes y sugerencias del documento se distinguieron de la solicitud de
integrar lo añadido al repositorio.

## Procedencia

- Repositorio: https://github.com/Eliseo-Villalobos/ProyectoRPG
- `master`: `f8c7d38`, versión anterior del motor y la historia.
- Rama con las novedades: `historia`, commit `ebbdad8`.
- Ampliación de entrega incorporada posteriormente: `d4681f9`, con introducción,
  menús, registro de finales, nuevas opciones y documentos de rutas.
- Rama de trabajo: `entrega-final`.
- Clon de revisión: `.codex_tmp/upstream/`, excluido del control de versiones.

La rama `historia` se incorporó por avance directo sobre una rama local nueva.
Se conservaron los archivos de interfaz y todos los recursos gráficos existentes.
La interfaz y los recursos gráficos se incorporan a esta rama junto con las
correcciones posteriores del motor y la historia.

## Qué se integró

La historia pasa de 123 escenas y 103 decisiones a **330 escenas y 307 decisiones**.
Hay **22 finales narrativos más `game_over`**. Se incorporaron los nuevos episodios,
las épocas adicionales, los eventos `deuda_1`, `deuda_2`, `deuda_3` y las correcciones
de coherencia del equipo. También llegaron `analisis.py` y `simulacion.py`.

La interfaz mantiene la presentación inmersiva y el arte pixel art:

- El HUD muestra vida actual/máxima, decisiones, deuda y agotamiento.
- El botón de cama o la tecla **C** abre las acciones disponibles de descanso,
  salud y trabajo. Cada botón conserva el índice de la opción del motor.
- Las decisiones narrativas permanecen en el diálogo; las acciones fijas tienen
  su propio panel para no cubrir la escena con opciones adicionales.
- Los requisitos de objetos y dinero, bloqueos, cansancio y esperas filtran los
  botones mediante las funciones del motor.
- Los cobros sustituyen temporalmente la escena, formatean `{deuda}` y permiten
  volver al nodo guardado en `regreso`. No se ofrecen acciones fijas durante ellos.
- La ampliación visual añade dieciséis fondos propios para 57 escenas: negocios,
  épocas, museo, laboratorio, resistencia, refugios y otros lugares nuevos. El
  juego cuenta con treinta y dos fondos reutilizables y títulos por lugar.
- Se ampliaron los iconos de inventario y las reacciones de los personajes para
  los objetos y contextos nuevos.

Se mantienen los parámetros de balance del equipo: vida máxima, energía de 0 a 100,
deuda, agotamiento, precios y tiempos de espera. Se corrigieron dos compras sin
requisito de saldo y el reinicio de deuda al pagar en contextos sin cobros. Las
acciones fijas se bloquean en escenas de peligro inmediato mediante `SIN_ACCIONES`.

## Correcciones y persistencia

- Pagar la deuda liquida también los contadores de turnos y nivel durante viajes
  temporales o cuando los cobros están pausados. Una deuda nueva empieza desde cero.
- Comprar fruta cuesta al menos una moneda disponible; el recuerdo requiere diez.
- La lista explícita `SIN_ACCIONES` impide descansar, trabajar o ir al médico en
  redadas, persecuciones, juicios y momentos de peligro inmediato.
- `partidas.py` guarda JSON con escritura atómica y valida los datos antes de cargar.
  Conserva estadísticas, flags, inventario, esperas, deuda, nodo de regreso,
  resultado, fondo y preferencia de animaciones.
- Hay una ranura automática en `partidas/partida.json`. El menú permite guardar y
  continuar; los archivos dañados no sustituyen el estado actual. Los tests usan
  archivos temporales o desactivan el autoguardado para no tocar partidas reales.

## Comprobaciones

La segunda integración conserva todas las correcciones locales, incorpora el menú
`match-case` de consola y garantiza dos opciones narrativas disponibles. El registro
de finales usa `finales.py`, escritura atómica y validación de JSON. En consola se
rechazan caracteres numéricos no convertibles y entradas de tamaño excesivo. La
interfaz incorpora introducción y consulta de finales. Se corrigió el archivo
`gitignore` recibido, integrándolo en `.gitignore`.

Las 23 secuencias de `docs/RUTAS.md` y `docs/rutas.json` se regeneraron con este motor;
`verificar_entrega.py` las reproduce y verifica el registro persistente y las entradas
inválidas. La documentación de estructuras de consola se conserva en
`docs/README_CONSOLA.md`. Se retiró la referencia al material audiovisual por
indicación del usuario.

- `verificar_actualizacion.py`: requisitos, bloqueos, límites, agotamiento,
  recuperación, esperas, tres niveles de cobro, vencimiento, muerte en cobro,
  regreso a la historia, liberación y reinicio temporal; botones gráficos contra
  los resultados del motor.
- `verificar_interfaz.py`: cuatro personajes, todas las escenas y sus opciones,
  recursos gráficos y correspondencia completa de índices.
- `verificar_dinamica.py`: expresiones, texto progresivo, decisiones rápidas,
  movimiento y desactivación de animaciones.
- `verificar_inmersiva.py`: cuadros a 960×640, recursos, mochila y pantalla completa.
- `simulacion.py`: 3 000 partidas por personaje y estrategia, 24 000 en total.
  Las estrategias al azar alcanzaron los 23 desenlaces; las sensatas no tuvieron
  derrotas en esa muestra. Los promedios impresos estuvieron entre 88 y 110 pasos.
- `analisis.py`: no reportó requisitos imposibles. Conserva avisos de posibles
  reapariciones o menciones que el contexto identifica como intencionales; no es
  una demostración de coherencia narrativa completa.

## Revisión final de coherencia

- La interfaz muestra la introducción al abrir el juego.
- El collar de hielo reinicia la partida sin provocar un error de guardado.
- Un reinicio de tiempo ya no borra la marca que se gana en la misma decisión.
- Los textos que se aplican a la protagonista dejaron de usar formas masculinas
  para Manzanuela y Melonie.
- Si abonaste 100 monedas a Don Mango, en `c1_10` solo te cobra las 200 restantes.
- Después de destruir el Crono-3000 ya no se puede vender en `g_02`.
- Se ajustaron textos que contradecían decisiones previas: el local rentado,
  el viaje del tío, el chatarrero, la chapa, la nota anónima, la radio de la
  comisaría, la campana, la doctora Pitahaya, el yate y las frutas congeladas.
- `docs/RUTAS.md` y `docs/rutas.json` se regeneraron con la historia corregida, y las
  líneas de evidencia de `docs/README_CONSOLA.md` corresponden a esta versión.

## Pendientes de alcance

El requisito académico de «300 decisiones» necesita confirmación: hay 307 nodos
con opciones en todo el grafo, pero una partida no recorre todos. Las simulaciones
no acreditan 300 decisiones por partida.

Los epílogos personalizados y ajustes adicionales de balance siguen siendo mejoras
opcionales del documento de contexto. Los fondos se comparten entre escenas del mismo lugar;
no hay una ilustración individual por cada uno de los 330 nodos.
