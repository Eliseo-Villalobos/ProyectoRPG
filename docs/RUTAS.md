# Rutas y finales de Frutinovela

La historia tiene **307 decisiones** y **23 finales** (contando `game_over`). El esquema visual está en `docs/rutas.png`.

Para cada final se muestra una **partida real** jugada con el motor del juego. La **secuencia de números** es exactamente lo que hay que teclear después de la introducción (el primer número elige al personaje), así que cualquiera puede reproducir la ruta. Las **decisiones clave** son las que cambian de capítulo o de línea.

> Nota: las secuencias corresponden a la versión entregada de `historia.py`. Si la historia cambia, pueden dejar de coincidir.

## Resumen

| Final | Línea donde termina | Personaje | Decisiones |
| --- | --- | --- | --- |
| EL CONGELADOR SIGUE ENCENDIDO | Capítulo 5 | Manzanuela | 116 |
| EL FUGITIVO | Capítulo 3 | Cocardo | 95 |
| JUSTICIA | Capítulo 5 | Manzanuela | 102 |
| REDENCIÓN | Capítulo 3 | Manzanuela | 92 |
| SABOR CEREZA | Capítulo 5 | Manzanuela | 127 |
| DOBLE SABOR | Capítulo 5 | Cocardo | 127 |
| SOCIOS OTRA VEZ | Capítulo 5 | Manzanuela | 125 |
| EL RETIRO | Cambio de giro | Manzanuela | 40 |
| EL IMPERIO HELADO | Línea del triunfo | Melonie | 126 |
| TRIUNFO LIMPIO | Viajes en el tiempo | Cocardo | 100 |
| SÁLVESE QUIEN PUEDA | Línea zombie | Manzanuela | 84 |
| FRUTILANDIA BAJO CERO | Línea zombie | Manzanuela | 103 |
| EL HÉROE | Línea zombie | Melonie | 105 |
| NIEVE FRUTOMBI | Línea zombie | Manzanuela | 110 |
| LA RECETA | Viajes en el tiempo | Manzanuela | 96 |
| FUERA DE TIEMPO | Viajes en el tiempo | Manzanuela | 97 |
| SEGUNDA OPORTUNIDAD | Viajes en el tiempo | Manzanuela | 97 |
| NEGOCIO REDONDO | Cambio de giro | Cocardo | 40 |
| CIUDADANO EJEMPLAR | Cambio de giro | Naranjo | 41 |
| GAME OVER | Cambio de giro | Melonie | 29 |
| EL ORIGEN | Viajes en el tiempo | Cocardo | 101 |
| EN VIVO | Línea del triunfo | Manzanuela | 123 |
| CUENTAS PENDIENTES | Cobro de deuda | Naranjo | 24 |

## EL CONGELADOR SIGUE ENCENDIDO

**Personaje:** Manzanuela · **Decisiones:** 116

**Secuencia de números:**

```
2 1 2 2 1 3 1 3 3 2 2 3 1 2 1 1 3 2 1 2 1 2 2 2 1 3 1 3 3 1 3 3 3 1 3 2 3 1 2 3 3 1 1 2 2 3 2 2 3 3 1 2 2 2 3 2 2 1 4 3 2 3 3 2 3 2 1 3 1 2 1 1 1 2 2 3 1 3 3 1 1 3 1 3 1 3 3 2 3 2 2 2 2 2 3 2 1 2 3 1 1 1 1 2 2 2 3 3 2 3 1 3 1 3 3 3
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_x3` opción 1: «Confrontar a Cereza» → Capítulo 4
- `c4_07` opción 1: «Declararte culpable para acabar pronto» → Capítulo 5
- `c5_04` opción 3: «Romper la carta y no hacer nada» → FINAL

> FINAL: EL CONGELADOR SIGUE ENCENDIDO. Manzanuela cumple su condena en silencio. Afuera, Nieves Cereza vende más que nunca y, en el sótano, las frutas siguen esperando que alguien abra la puerta. Continuará...

## EL FUGITIVO

**Personaje:** Cocardo · **Decisiones:** 95

**Secuencia de números:**

```
1 1 2 1 1 4 2 3 3 2 1 1 2 3 2 4 3 1 1 1 2 1 2 2 1 1 3 2 3 2 1 4 1 1 2 2 2 1 1 3 3 2 3 1 3 2 3 3 2 1 1 1 1 1 2 2 1 3 2 1 1 2 3 3 1 3 2 3 3 3 2 2 2 1 1 3 2 4 3 3 3 1 2 2 1 1 2 1 4 2 1 2 1 1 3
```

**Decisiones clave:**

- `1` opción 1: «Cocardo, el coco: el más ahorrador (500 monedas), pero se cansa rápido» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 1: «Sentirte orgulloso» → Capítulo 3
- `c3_lib` opción 3: «Huir del pueblo» → FINAL

> FINAL: EL FUGITIVO. Cocardo cambia de nombre y vende raspados en otro pueblo. Cada vez que oye una sirena, se le cae la cuchara.

## JUSTICIA

**Personaje:** Manzanuela · **Decisiones:** 102

**Secuencia de números:**

```
2 1 1 3 3 2 1 2 1 2 1 2 1 2 1 1 3 2 3 2 1 2 2 1 2 2 2 2 2 3 1 2 3 1 3 2 1 3 2 2 3 2 3 3 1 2 1 3 3 2 2 1 2 2 2 2 1 2 1 3 3 3 1 1 1 3 1 3 3 1 1 3 2 3 2 3 1 3 3 1 1 1 1 2 3 2 4 2 2 3 1 3 2 3 3 3 4 2 2 3 3 3
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 2: «Ir a la biblioteca a buscar recetas de verdad» → Capítulo 2
- `c2_fin4` opción 1: «Sentirte orgulloso» → Capítulo 3
- `c3_x3` opción 2: «Fingir que no viste nada» → Capítulo 4
- `c4_06` opción 3: «Soltar la verdad: «¡Revisen el congelador!»» → Capítulo 5
- `c5_09` opción 3: «Echarle toda la culpa a Cereza y lavarte las manos» → FINAL

> FINAL: JUSTICIA. Las frutas son liberadas. Cereza y Manzanuela comparten pasillo en la prisión de Frutilandia. El Crono-3000 queda bajo llave en la comisaría.

## REDENCIÓN

**Personaje:** Manzanuela · **Decisiones:** 92

**Secuencia de números:**

```
2 3 3 1 3 1 3 1 1 2 2 1 3 1 3 3 2 1 3 1 1 2 2 3 3 2 3 3 1 4 2 1 1 3 1 1 1 4 2 2 2 2 2 2 3 2 2 1 1 3 3 2 2 1 1 1 2 2 1 3 1 1 3 2 1 2 2 3 1 3 2 3 1 3 2 3 2 1 2 3 3 1 2 1 4 2 3 1 2 3 1 1
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 3: «Brindar con nieve» → Capítulo 3
- `c3_lib` opción 1: «Entregarte a la policía» → FINAL

> FINAL: REDENCIÓN. Las frutas no olvidan, pero ven que Manzanuela dice la verdad. Cumple su castigo y, al salir, Fresa lo espera con una receta de nieve honesta.

## SABOR CEREZA

**Personaje:** Manzanuela · **Decisiones:** 127

**Secuencia de números:**

```
2 3 1 1 3 3 1 1 2 3 1 1 2 2 1 2 1 3 2 1 2 1 2 2 2 1 1 3 2 3 4 3 1 2 1 2 3 3 1 2 3 2 3 3 1 3 3 3 1 4 3 1 1 1 3 1 2 1 4 2 1 3 1 3 1 2 2 1 1 3 2 3 3 2 1 3 2 3 1 1 3 3 3 2 3 3 2 3 1 3 3 3 3 2 3 3 2 2 2 3 2 1 3 1 3 3 2 3 3 2 4 2 2 1 2 1 3 2 3 1 2 2 2 1 1 3 1
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_x3` opción 3: «Tomarle fotos a las huellas» → Capítulo 4
- `c4_08` opción 2: «Regresar de noche a liberar a las frutas» → Capítulo 5
- `c5_11` opción 1: «Empujarla adentro» → FINAL

> FINAL: SABOR CEREZA. Manzanuela recupera la nevería. El nuevo sabor del mes es cereza. Nada cambió: solo quién está del otro lado del hielo.

## DOBLE SABOR

**Personaje:** Cocardo · **Decisiones:** 127

**Secuencia de números:**

```
1 1 2 1 2 4 3 3 3 1 2 3 2 2 3 2 3 2 1 1 1 1 1 3 1 2 3 3 3 1 2 1 1 2 2 3 2 2 4 1 1 2 3 3 2 3 1 2 3 1 1 3 3 1 1 1 4 2 1 4 1 1 3 2 3 1 1 3 2 1 2 3 1 2 1 3 2 1 2 1 3 2 1 3 2 3 1 2 5 3 3 1 1 3 2 1 3 2 1 1 1 1 1 2 1 2 3 2 2 1 1 1 2 1 2 1 3 2 2 1 1 2 1 3 1 2 3
```

**Decisiones clave:**

- `1` opción 1: «Cocardo, el coco: el más ahorrador (500 monedas), pero se cansa rápido» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 3: «Brindar con nieve» → Capítulo 3
- `c3_x3` opción 1: «Confrontar a Cereza» → Capítulo 4
- `c4_08` opción 2: «Regresar de noche a liberar a las frutas» → Capítulo 5
- `c5_11` opción 3: «Jalarla contigo al caer» → FINAL

> FINAL: DOBLE SABOR. Cereza y Cocardo quedan congelados juntos. Años después, alguien encuentra el congelador y prueba la escarcha...

## SOCIOS OTRA VEZ

**Personaje:** Manzanuela · **Decisiones:** 125

**Secuencia de números:**

```
2 2 2 1 1 2 2 1 2 1 3 1 1 4 3 1 2 2 3 1 3 3 1 1 1 3 3 3 1 2 2 3 1 3 2 3 2 2 1 2 3 2 2 1 3 2 2 3 2 2 1 2 3 2 2 3 3 2 3 1 2 1 2 2 2 1 1 2 2 2 1 1 2 3 2 4 2 3 2 1 1 2 1 2 1 2 1 4 2 3 2 2 2 1 3 2 2 1 3 3 5 1 3 1 2 2 2 3 1 4 3 2 3 3 2 1 3 1 3 1 2 1 1 2 3
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_x3` opción 2: «Fingir que no viste nada» → Capítulo 4
- `c4_08` opción 2: «Regresar de noche a liberar a las frutas» → Capítulo 5
- `c5_08` opción 3: «Proponerle volver a ser socios» → FINAL

> FINAL: SOCIOS OTRA VEZ. Manzanuela y Cereza se reparten el negocio. Ninguno de los dos vuelve a dormir tranquilo: cada uno sabe de lo que el otro es capaz.

## EL RETIRO

**Personaje:** Manzanuela · **Decisiones:** 40

**Secuencia de números:**

```
2 2 2 1 1 1 1 1 1 3 1 2 3 1 2 2 2 2 2 3 1 2 1 2 1 1 3 2 3 4 2 2 3 1 3 2 1 1 2 2
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_pol` opción 1: «Aceptar la clausura con humildad» → Cambio de giro
- `g_09` opción 2: «Cerrar y dedicarte a viajar» → FINAL

> FINAL: EL RETIRO. Manzanuela vive en una playa lejos de Frutilandia. No vende nada y no congela a nadie.

## EL IMPERIO HELADO

**Personaje:** Melonie · **Decisiones:** 126

**Secuencia de números:**

```
3 3 1 2 2 1 3 2 2 2 3 2 1 3 2 3 2 2 3 3 1 2 3 2 3 3 3 3 2 1 3 3 3 3 3 1 2 2 3 3 2 2 2 2 1 1 1 3 1 3 2 2 2 2 3 2 2 3 3 2 1 2 2 1 2 2 1 1 1 1 1 2 1 2 2 3 1 1 3 1 1 2 3 2 2 2 3 3 3 2 1 2 1 2 1 3 2 3 1 3 3 5 4 2 4 2 3 2 2 1 3 1 2 1 3 1 1 3 1 2 2 2 1 1 2 2
```

**Decisiones clave:**

- `1` opción 3: «Melonie, el melón: la más resistente (120 de vida), trae su teléfono» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_x3` opción 3: «Tomarle fotos a las huellas» → Capítulo 4
- `c4_04` opción 4: «Dejarlos buscar tranquilamente: no hay nada» → Línea del triunfo
- `t_08` opción 2: «Exportar a todo el mundo» → FINAL

> FINAL: EL IMPERIO HELADO. Nieves Melonie tiene mil sucursales. Frutilandia está cada vez más vacía y nadie se atreve a preguntar por qué.

## TRIUNFO LIMPIO

**Personaje:** Cocardo · **Decisiones:** 100

**Secuencia de números:**

```
1 1 2 1 2 1 2 1 2 3 1 3 2 2 1 3 2 1 1 1 1 3 2 2 1 1 3 1 1 2 2 1 2 1 1 2 3 2 1 3 1 1 1 3 2 2 3 1 3 2 3 2 2 1 2 1 5 3 1 3 2 1 3 2 2 2 3 2 3 1 3 1 3 3 1 1 1 2 4 1 1 1 1 3 2 1 3 2 2 4 1 2 3 1 2 3 1 1 2 4
```

**Decisiones clave:**

- `1` opción 1: «Cocardo, el coco: el más ahorrador (500 monedas), pero se cansa rápido» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_11` opción 1: «Girar la perilla más allá de -273» → Viajes en el tiempo
- `v_09` opción 4: «Usar el saborizador cuántico: sabor perfecto, cero víctimas» → FINAL

> FINAL: TRIUNFO LIMPIO. Cocardo se vuelve la fruta más rica de Frutilandia con un sabor que no le cuesta la libertad a nadie. El Crono-3000 termina en un museo.

## SÁLVESE QUIEN PUEDA

**Personaje:** Manzanuela · **Decisiones:** 84

**Secuencia de números:**

```
2 2 1 1 2 2 1 2 2 2 2 3 3 1 1 2 2 1 3 3 1 1 2 1 1 1 2 3 3 2 4 3 3 1 2 3 2 1 4 3 3 2 3 2 2 2 2 3 3 1 2 2 3 2 4 2 3 1 1 2 2 3 3 2 2 2 3 3 3 2 3 2 2 2 3 1 1 2 1 3 2 1 1 3
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 3: «Brindar con nieve» → Capítulo 3
- `c3_05` opción 3: «No hacer nada: ya volverá la luz» → Línea zombie
- `z_05` opción 3: «Robar un camión y abandonar Frutilandia» → FINAL

> FINAL: SÁLVESE QUIEN PUEDA. Manzanuela escapa en el camión. Por el retrovisor, Frutilandia se cubre de escarcha.

## FRUTILANDIA BAJO CERO

**Personaje:** Manzanuela · **Decisiones:** 103

**Secuencia de números:**

```
2 2 3 2 3 3 1 1 2 1 3 2 3 1 3 3 3 1 2 1 3 3 1 2 3 1 3 2 1 4 2 2 3 1 3 2 2 2 2 1 1 2 2 1 3 3 3 2 1 3 1 3 1 1 1 2 3 4 3 3 3 3 3 1 3 1 3 1 2 2 3 3 1 1 3 2 3 1 3 1 2 2 2 2 3 3 2 3 3 3 1 1 2 2 1 2 2 1 3 2 2 1 2
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 3: «Brindar con nieve» → Capítulo 3
- `c3_05` opción 3: «No hacer nada: ya volverá la luz» → Línea zombie
- `z_09` opción 2: «Mejor congelar todo el pueblo con el Crono-3000» → FINAL

> FINAL: FRUTILANDIA BAJO CERO. El pueblo entero queda congelado, frutombis incluidos. Manzanuela es la única fruta despierta en un pueblo de estatuas.

## EL HÉROE

**Personaje:** Melonie · **Decisiones:** 105

**Secuencia de números:**

```
3 2 2 1 1 4 3 2 1 2 3 1 2 2 3 3 2 1 3 2 1 1 2 1 2 3 2 1 3 1 3 2 1 3 3 2 2 2 3 3 1 1 2 2 1 2 1 2 1 1 1 2 2 3 1 2 3 3 2 1 3 2 2 2 1 2 1 3 3 1 3 3 2 3 3 3 3 2 1 3 3 2 2 2 1 1 2 2 1 3 2 2 4 1 2 3 1 2 3 1 3 2 2 1 3
```

**Decisiones clave:**

- `1` opción 3: «Melonie, el melón: la más resistente (120 de vida), trae su teléfono» → Capítulo 1
- `c1_11` opción 1: «Empezar a pensar en quién sería buen... sabor» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_05` opción 3: «No hacer nada: ya volverá la luz» → Línea zombie
- `z_09` opción 3: «Salir tú como carnada para alejar a la horda» → FINAL

> FINAL: EL HÉROE. Melonie aleja a la horda y le da tiempo a Piñón de encender la caldera. El pueblo se salva y le levanta una estatua.

## NIEVE FRUTOMBI

**Personaje:** Manzanuela · **Decisiones:** 110

**Secuencia de números:**

```
2 1 3 3 2 3 2 1 2 1 1 2 3 3 3 3 3 1 2 2 2 3 1 1 2 2 4 1 2 1 3 3 1 2 2 2 1 1 3 1 2 2 1 1 3 3 3 3 1 1 1 2 1 1 1 2 2 4 1 3 3 3 1 3 3 3 1 2 2 2 2 3 2 1 4 2 2 2 3 2 2 2 2 2 2 1 1 2 1 1 3 1 3 3 2 3 1 2 3 2 1 2 2 1 2 1 2 2 3 3
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 1: «Empezar a pensar en quién sería buen... sabor» → Capítulo 2
- `c2_fin4` opción 1: «Sentirte orgulloso» → Capítulo 3
- `c3_05` opción 4: «Confiar en que tu «diablito» aguante» → Línea zombie
- `z_10` opción 3: «Proponer un negocio nuevo: «Nieve Frutombi», 100% legal» → FINAL

> FINAL: NIEVE FRUTOMBI. Las frutas donan su escarcha por voluntad propia y cobran regalías. Es el primer negocio honesto de Manzanuela.

## LA RECETA

**Personaje:** Manzanuela · **Decisiones:** 96

**Secuencia de números:**

```
2 2 2 2 2 4 3 1 1 2 2 2 1 2 1 3 2 1 2 1 3 2 1 2 2 2 2 2 3 1 2 1 2 1 2 3 2 2 2 1 1 1 1 3 3 1 3 3 3 3 2 1 3 1 3 1 3 1 2 2 3 3 2 1 2 1 1 2 4 2 1 3 2 3 3 3 3 1 3 1 3 1 1 2 1 1 3 2 1 1 2 3 2 2 1 2
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 2: «Ir a la biblioteca a buscar recetas de verdad» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_11` opción 1: «Girar la perilla más allá de -273» → Viajes en el tiempo
- `v_03` opción 2: «Darle tu receta de nieve honesta» → FINAL

> FINAL: LA RECETA. Tu yo del pasado abre una nevería honesta. Nunca hay congelador ni víctimas. Tú te desvaneces sonriendo: esa versión de ti ya no hace falta.

## FUERA DE TIEMPO

**Personaje:** Manzanuela · **Decisiones:** 97

**Secuencia de números:**

```
2 2 2 3 2 3 1 3 3 1 3 3 2 3 1 2 2 3 3 2 1 1 3 1 2 2 4 2 2 2 3 3 1 3 1 2 1 1 1 2 2 3 2 2 3 1 3 2 3 3 2 3 2 3 3 1 3 3 3 3 1 4 1 3 2 3 2 1 3 2 3 3 1 1 2 3 1 2 3 2 2 4 3 3 3 1 1 3 4 1 1 2 1 3 1 3 2
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 2: «Ir a la biblioteca a buscar recetas de verdad» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_11` opción 1: «Girar la perilla más allá de -273» → Viajes en el tiempo
- `v_05` opción 2: «Quedarte a vivir en el pasado» → FINAL

> FINAL: FUERA DE TIEMPO. Manzanuela se queda en el pasado y se vuelve un recuerdo borroso que nadie sabe ubicar.

## SEGUNDA OPORTUNIDAD

**Personaje:** Manzanuela · **Decisiones:** 97

**Secuencia de números:**

```
2 3 3 2 2 1 2 1 2 3 3 2 2 2 1 3 1 2 1 1 3 2 1 1 1 3 3 3 1 4 3 3 1 2 2 2 1 2 1 3 2 1 2 2 2 3 1 3 2 3 4 1 3 1 4 1 1 3 3 1 2 2 2 2 3 3 3 2 2 2 2 1 4 3 3 2 2 4 3 2 1 3 1 3 2 2 2 3 1 5 2 3 2 1 2 3 1
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_11` opción 1: «Girar la perilla más allá de -273» → Viajes en el tiempo
- `v_09` opción 1: «Atraparla antes de que caiga» → FINAL

> FINAL: SEGUNDA OPORTUNIDAD. Fresa no cae. Te mira raro y dice: «Tu nieve sigue siendo una estafa». Es lo más bonito que has oído.

## NEGOCIO REDONDO

**Personaje:** Cocardo · **Decisiones:** 40

**Secuencia de números:**

```
1 1 2 2 1 1 2 1 2 3 3 2 2 1 1 1 2 1 2 3 1 2 2 3 2 2 2 1 1 1 2 2 1 1 3 2 3 3 3 1
```

**Decisiones clave:**

- `1` opción 1: «Cocardo, el coco: el más ahorrador (500 monedas), pero se cansa rápido» → Capítulo 1
- `c1_pol` opción 1: «Aceptar la clausura con humildad» → Cambio de giro
- `g_09` opción 1: «Reinvertir el premio en el negocio» → FINAL

> FINAL: NEGOCIO REDONDO. El nuevo local de Cocardo se llena todos los días. No es famoso ni millonario, pero duerme de corrido.

## CIUDADANO EJEMPLAR

**Personaje:** Naranjo · **Decisiones:** 41

**Secuencia de números:**

```
4 1 3 2 1 1 3 1 2 2 3 1 1 1 1 2 1 3 1 3 1 3 3 1 2 2 2 3 1 3 1 1 2 1 2 2 1 2 3 1 3
```

**Decisiones clave:**

- `1` opción 4: «Naranjo, la naranja: pura energía, casi sin dinero, con bicicleta y copia de llaves» → Capítulo 1
- `c1_pol` opción 1: «Aceptar la clausura con humildad» → Cambio de giro
- `g_09` opción 3: «Aceptar también la medalla al mérito ciudadano» → FINAL

> FINAL: CIUDADANO EJEMPLAR. Naranjo pasa de casi villano a héroe del pueblo.

## GAME OVER

**Personaje:** Melonie · **Decisiones:** 29

**Secuencia de números:**

```
3 1 2 2 3 1 2 1 1 3 1 1 1 1 2 5 2 3 3 1 2 4 2 1 2 1 2 2 3
```

**Decisiones clave:**

- `1` opción 3: «Melonie, el melón: la más resistente (120 de vida), trae su teléfono» → Capítulo 1
- `c1_04` opción 1: «Encenderlo en modo normal» → deuda
- `deuda_1` opción 2: «Romper el recado» → Capítulo 1
- `c1_r3` opción 1: «Revisarlo con cuidado» → deuda
- `deuda_2` opción 2: «Aguantar la golpiza» → Capítulo 1
- `c1_pol` opción 1: «Aceptar la clausura con humildad» → deuda
- `deuda_3` opción 2: «Pelear por tu vida» → Cambio de giro
- `g_ka1` opción 3: «[Trabajo] Hacer un turno extra en el mercado (+50 monedas, -25 energia)» → FINAL

> Melonie se ha quedado sin vida. FIN DEL JUEGO.

## EL ORIGEN

**Personaje:** Cocardo · **Decisiones:** 101

**Secuencia de números:**

```
1 3 1 1 2 2 1 3 1 2 2 3 1 3 2 3 1 2 1 2 1 1 3 3 3 2 4 1 2 2 3 3 3 3 3 3 2 2 1 1 2 3 2 1 4 2 3 3 2 1 2 1 2 2 3 1 3 1 1 3 1 3 2 3 2 1 1 1 3 3 2 3 2 1 1 2 4 3 2 4 2 3 2 2 3 1 1 1 2 1 1 1 4 2 3 2 4 3 3 1 4
```

**Decisiones clave:**

- `1` opción 1: «Cocardo, el coco: el más ahorrador (500 monedas), pero se cansa rápido» → Capítulo 1
- `c1_11` opción 1: «Empezar a pensar en quién sería buen... sabor» → Capítulo 2
- `c2_fin4` opción 2: «Sentir culpa» → Capítulo 3
- `c3_11` opción 1: «Girar la perilla más allá de -273» → Viajes en el tiempo
- `v_09` opción 4: «Meter el meteorito azul en el Crono-3000» → FINAL

> FINAL: EL ORIGEN. Sin su núcleo de estrella helada, el Crono-3000 se vuelve un congelador común. Nadie más volverá a quedar atrapado en él. Cocardo abre una nevería normal, con hielo normal y frutas libres.

## EN VIVO

**Personaje:** Manzanuela · **Decisiones:** 123

**Secuencia de números:**

```
2 3 1 2 2 1 3 2 1 1 2 3 1 1 2 3 2 1 2 3 1 1 2 1 2 3 4 3 2 3 2 1 1 1 2 3 3 1 4 3 2 1 2 2 1 3 3 3 3 3 1 1 2 3 2 4 3 1 2 1 3 2 1 3 3 1 2 1 3 1 2 2 1 1 2 1 1 2 1 1 1 2 2 3 3 2 4 3 3 1 1 2 2 3 1 1 2 4 2 3 2 3 3 1 3 1 1 1 3 2 1 4 1 1 3 1 2 2 4 1 3 1 3
```

**Decisiones clave:**

- `1` opción 2: «Manzanuela, la manzana: equilibrada y desconfiada, trae una libreta de pistas» → Capítulo 1
- `c1_11` opción 3: «Irte a dormir» → Capítulo 2
- `c2_fin4` opción 3: «Brindar con nieve» → Capítulo 3
- `c3_x3` opción 2: «Fingir que no viste nada» → Capítulo 4
- `c4_01` opción 4: «Ya sabes qué son: tenderle una trampa a Cereza» → Línea del triunfo
- `t_06` opción 3: «Confesar la verdad frente a todo el pueblo» → FINAL

> FINAL: EN VIVO. Manzanuela confiesa todo frente a las cámaras. Las frutas son liberadas esa misma noche y Manzanuela va a prisión. Desde entonces, en Frutilandia nadie vota sin preguntar de dónde salen los sabores.

## CUENTAS PENDIENTES

**Personaje:** Naranjo · **Decisiones:** 24

**Secuencia de números:**

```
4 2 3 4 4 1 3 1 2 1 1 1 2 3 2 3 3 2 3 1 3 2 4 2
```

**Decisiones clave:**

- `1` opción 4: «Naranjo, la naranja: pura energía, casi sin dinero, con bicicleta y copia de llaves» → Capítulo 1
- `c1_03` opción 1: «Rentar el local del centro (150 monedas)» → deuda
- `deuda_1` opción 1: «Trabajar un turno extra para Don Mango» → Capítulo 1
- `c1_05` opción 3: «Mezclarle la fruta que no vendiste en el puesto» → deuda
- `deuda_2` opción 2: «Aguantar la golpiza» → Capítulo 1
- `c1_06` opción 4: «[Trabajo] Hacer un turno extra en el mercado (+50 monedas, -25 energia)» → deuda
- `deuda_3` opción 2: «Pelear por tu vida» → FINAL

> FINAL: CUENTAS PENDIENTES. Don Mango nunca perdona una deuda. Nadie en Frutilandia volvió a saber de Naranjo.