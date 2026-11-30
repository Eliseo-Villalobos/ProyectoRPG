> Referencia de consola procedente de la actualización del equipo. Las líneas citadas corresponden a la versión actual; consulta el README principal para la interfaz y las correcciones integradas.

# Frutinovela RPG

Videojuego de decisiones en Python basado en la frutinovela de la nevería de Cocardo.
**Modalidad:** en equipo (mínimo 300 decisiones) · **Lenguaje:** Python 3.10 o superior (usa `match-case`).

**Equipo:** Eliseo Villalobos Reveles y Santiago Gabriel Rentería Hernández.

## Cómo jugar

```bash
python juego.py
```

1. En el menú principal elige **1. Jugar**.
2. Lee la introducción (Enter para pasar de página) y elige a tu personaje.
3. En cada escena escribe el **número** de la opción y presiona Enter. Si escribes algo inválido, el juego te lo vuelve a pedir.
4. Al terminar puedes volver a jugar. En **3. Finales desbloqueados** ves cuántos finales llevas.

## Archivos

| Archivo | Contenido |
|---|---|
| `juego.py` | **Archivo principal.** Motor, reglas, menú, interfaz de consola |
| `personajes.py` | Personajes jugables y funciones del jugador |
| `historia.py` | Introducción y los nodos de la historia (307 decisiones) |
| `docs/rutas.png` / `docs/rutas.pdf` | Esquema visual de la historia, las líneas y los finales |
| `docs/RUTAS.md` | Una partida reproducible para llegar a cada uno de los 23 finales |

## Estructuras de programación usadas (explicación breve)

- **Diccionarios como grafo de la historia:** cada nodo de `historia` es una escena con su texto y una lista de opciones. Cada opción indica a qué nodo lleva (`destino`), qué cambia (`efectos`) y qué necesita para aparecer (`requiere`, `bloquea`, `requiere_dinero`). Así, 307 decisiones se manejan con un solo ciclo, sin cientos de `if`.
- **Variables de estado:** el jugador es un diccionario con vida, dinero, energía, inventario (lista) y flags (conjunto `set`) que recuerdan lo que hizo. Las decisiones posteriores los consultan.
- **Condicionales `if / elif / else`:** deciden qué opciones se muestran, qué pasa al elegir y las reglas de deuda y cansancio.
- **Selección múltiple `match-case`:** menú principal y menú de "volver a jugar". Además hay una cadena de `elif` en `aplicar_efectos`.
- **Ciclos `while` / `for`:** el ciclo de la partida, el menú, la validación de entrada y los recorridos de opciones y efectos.
- **Funciones:** la lógica (`procesar_decision`, `opciones_disponibles`…) está separada de la interfaz (`mostrar_escena`, `pedir_opcion`…).

## Evidencias para la lista de cotejo

| No. | Criterio | Evidencia verificable |
|---|---|---|
| 1.2 | Código fuente completo | `juego.py`, `personajes.py`, `historia.py` (código indentado y comentado) |
| 1.3 | Esquema de rutas | `docs/rutas.png` (diagrama) y `docs/RUTAS.md` (ruta escrita para cada final) |
| 2.1 | Introducción | Opción 1 del menú: 3 páginas de introducción (`historia.py`, `INTRODUCCION`, línea 7; `mostrar_introduccion` en `juego.py`, línea 241), luego la elección de personaje con su descripción. En la interfaz gráfica la introducción se abre sola al iniciar (`interfaz.py`, bloque principal) |
| 2.2 | Coherencia y cierre | Cualquier secuencia de `docs/RUTAS.md` llega a su final; cada final cierra la historia de su línea |
| 2.3 | Claridad de opciones | Opciones numeradas y la pregunta indica el rango: «Elige una opcion (1-4):» (`pedir_opcion`, línea 287) |
| 2.4 | Demostración y explicación | Explicación: sección «Estructuras de programación usadas» de este README. Rutas demostradas: `docs/RUTAS.md` |
| 3.1 | 300 decisiones | Al ejecutar, el juego imprime «Historia cargada: 307 decisiones» (`contar_decisiones`, línea 216; se imprime en la línea 362). Desglose por capítulo en `docs/rutas.png` |
| 3.2 | Al menos 2 opciones | `validar_historia` (`juego.py`, línea 203) exige que cada nodo tenga al menos 2 opciones sin condiciones, y lo revisa al arrancar |
| 3.3 | Consecuencias reales | Ruta A vs. B en `historia.py`: nodo `c3_05` (línea 493), ignorar el apagón lleva a la línea zombie y atenderlo sigue el capítulo 3. Nodo `c4_04` (línea 655), con la flag `sin_cajas` evitas la cárcel y entras a la línea del triunfo |
| 3.4 | Varios finales | 22 finales + `game_over`. Ver `docs/RUTAS.md` |
| 4.1 | Variables de estado | `crear_jugador` (`personajes.py`, línea 40); se consultan en `cumple_requisito` (`personajes.py`, línea 84) |
| 4.2 | if / elif / else | `procesar_decision` (`juego.py`, líneas 176–197); `revisar_estado` (líneas 144–174) |
| 4.3 | Selección múltiple | `match-case` en `menu_principal` (`juego.py`, líneas 330 y 339); `elif` encadenado en `aplicar_efectos` (`personajes.py`, líneas 62–74) |
| 4.4 | Funciones | 24 funciones en `juego.py` y 4 en `personajes.py`; el bloque principal solo valida y llama a `menu_principal` |
| 4.5 | Ciclos | `while` en `jugar` (`juego.py`, 303), `pedir_opcion` (286), `menu_principal` (322) y «volver a jugar» (333); `for` en `aplicar_efectos` (`personajes.py`, 61) |
| 4.6 | Validación de datos | `pedir_opcion` (`juego.py`, líneas 284–292): probar «hola», «0», «99», «-1» o Enter vacío; el juego vuelve a preguntar. Ctrl+C cierra sin error (línea 365) |
