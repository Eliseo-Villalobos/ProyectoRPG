# Rutas verificadas de Frutinovela

Estas rutas corresponden al motor integrado, con las correcciones de deuda, compras y escenas urgentes.
Hay 307 nodos de decisión en el grafo completo. Una partida no recorre todos.

Cada número elige una opción del motor. La primera entrada selecciona personaje y no incrementa el contador de decisiones.
En consola, avanza primero las tres páginas de introducción con Enter. En la interfaz gráfica, abre **C** en los pasos de cuidados indicados antes de pulsar su número.

El esquema general se conserva en `rutas.png` y `rutas.pdf`. `rutas.json` permite verificar automáticamente estas secuencias.

| Final | Personaje | Entradas | Decisiones del jugador |
|---|---|---:|---:|
| EL CONGELADOR SIGUE ENCENDIDO | Naranjo | 150 | 149 |
| EL FUGITIVO | Manzanuela | 122 | 121 |
| JUSTICIA | Naranjo | 157 | 156 |
| REDENCIÓN | Manzanuela | 140 | 139 |
| SABOR CEREZA | Manzanuela | 160 | 159 |
| DOBLE SABOR | Naranjo | 156 | 155 |
| SOCIOS OTRA VEZ | Manzanuela | 156 | 155 |
| EL RETIRO | Melonie | 57 | 56 |
| EL IMPERIO HELADO | Naranjo | 156 | 155 |
| TRIUNFO LIMPIO | Naranjo | 151 | 150 |
| SÁLVESE QUIEN PUEDA | Melonie | 108 | 107 |
| FRUTILANDIA BAJO CERO | Cocardo | 140 | 139 |
| EL HÉROE | Cocardo | 127 | 126 |
| NIEVE FRUTOMBI | Melonie | 130 | 129 |
| LA RECETA | Manzanuela | 123 | 122 |
| FUERA DE TIEMPO | Melonie | 117 | 116 |
| SEGUNDA OPORTUNIDAD | Naranjo | 129 | 128 |
| NEGOCIO REDONDO | Cocardo | 53 | 52 |
| CIUDADANO EJEMPLAR | Melonie | 56 | 55 |
| GAME OVER | Naranjo | 141 | 140 |
| EL ORIGEN | Manzanuela | 118 | 117 |
| EN VIVO | Melonie | 140 | 139 |
| CUENTAS PENDIENTES | Cocardo | 156 | 155 |

## EL CONGELADOR SIGUE ENCENDIDO

**Personaje:** Naranjo · **Decisiones:** 149 · **Nodo final:** `f_canon`

**Secuencia de números:**

```
4 2 1 4 4 3 2 2 3 2 2 1 2 1 1 1 2 2 1 3 4 2 2 3 3 2 2 2 1 3 3 3 2 5 1 1 1 1 2 1 3 4 3 2 1 3 2 3 2 4 1 4 2 3 2 1 3 2 1 4 3 4 2 3 3 1 3 1 2 2 4 3 2 4 1 2 1 1 3 4 4 3 1 3 4 3 1 2 2 3 2 2 2 4 2 2 1 1 3 4 1 3 4 1 1 4 1 3 1 3 1 2 1 2 1 2 3 2 1 3 1 1 1 3 1 2 3 1 2 1 1 1 2 1 3 2 2 3 5 1 4 2 3 1 1 2 2 2 2 3
```

**Pasos que requieren C en la interfaz:** 4, 5, 21, 30, 31, 32, 34, 42, 50, 52, 60, 62, 71, 80, 81, 85, 94, 100, 103, 106, 139, 141.

> FINAL: EL CONGELADOR SIGUE ENCENDIDO. Naranjo cumple su condena en silencio. Afuera, Nieves Cereza vende más que nunca y, en el sótano, las frutas siguen esperando que alguien abra la puerta. Continuará...

## EL FUGITIVO

**Personaje:** Manzanuela · **Decisiones:** 121 · **Nodo final:** `f_fugitivo`

**Secuencia de números:**

```
2 4 3 3 2 2 1 3 4 1 2 1 4 2 4 4 2 2 2 1 1 2 1 3 2 1 2 2 3 1 3 2 1 3 2 4 2 2 1 2 1 4 1 4 4 1 1 1 2 3 1 3 1 1 5 2 1 3 1 1 2 1 1 4 3 1 4 1 4 1 1 2 2 1 1 2 2 3 3 1 1 4 1 2 1 3 1 3 1 3 4 2 4 2 1 4 3 1 2 1 2 2 4 3 3 1 3 3 1 1 1 4 4 4 3 2 1 4 2 1 4 3
```

**Pasos que requieren C en la interfaz:** 2, 9, 13, 15, 16, 29, 36, 42, 44, 45, 55, 64, 65, 67, 69, 79, 82, 91, 93, 96, 103, 113, 114, 118, 121.

> FINAL: EL FUGITIVO. Manzanuela cambia de nombre y vende raspados en otro pueblo. Cada vez que oye una sirena, se le cae la cuchara.

## JUSTICIA

**Personaje:** Naranjo · **Decisiones:** 156 · **Nodo final:** `f_justicia`

**Secuencia de números:**

```
4 1 2 3 4 1 5 1 2 2 3 1 1 4 4 4 2 2 2 4 3 1 3 1 2 1 2 1 3 4 3 2 3 2 4 4 1 2 1 1 1 2 1 2 2 3 2 2 3 2 3 2 2 1 2 3 1 2 1 3 2 3 3 3 1 2 5 3 3 1 1 4 4 1 3 1 2 1 1 2 2 2 1 1 1 2 3 3 2 2 1 1 2 1 1 1 5 1 2 4 2 3 2 3 1 3 3 3 2 7 4 2 4 4 3 1 3 4 2 3 4 3 3 3 1 4 3 1 2 2 1 2 2 2 3 2 2 4 1 1 1 3 3 4 3 3 2 2 2 3 3 3 3 4 1 1 3
```

**Pasos que requieren C en la interfaz:** 5, 7, 14, 15, 16, 20, 21, 29, 30, 31, 35, 36, 67, 69, 72, 73, 97, 100, 104, 110, 113, 114, 118, 121, 126, 138, 144, 154.

> FINAL: JUSTICIA. Las frutas son liberadas. Cereza y Naranjo comparten pasillo en la prisión de Frutilandia. El Crono-3000 queda bajo llave en la comisaría.

## REDENCIÓN

**Personaje:** Manzanuela · **Decisiones:** 139 · **Nodo final:** `f_redencion`

**Secuencia de números:**

```
2 2 1 3 1 4 4 4 4 2 1 2 1 4 4 1 4 2 3 1 3 1 3 1 1 1 1 2 2 4 3 1 2 4 4 2 3 2 2 4 3 1 4 3 1 1 3 3 2 1 2 3 3 3 2 1 2 2 3 2 3 2 1 2 1 4 4 2 3 5 6 3 2 1 2 3 3 1 2 4 2 2 3 1 4 1 3 5 4 2 2 2 1 2 3 3 1 2 3 3 2 2 3 3 3 3 1 2 3 5 1 1 4 1 2 2 3 1 3 2 2 3 4 2 1 3 3 3 3 2 2 3 1 1 2 2 1 3 1 1
```

**Pasos que requieren C en la interfaz:** 7, 8, 9, 14, 15, 17, 30, 31, 34, 35, 40, 43, 66, 67, 70, 71, 72, 76, 77, 80, 85, 88, 89, 95, 96, 110, 113, 123.

> FINAL: REDENCIÓN. Las frutas no olvidan, pero ven que Manzanuela dice la verdad. Cumple su castigo y, al salir, Fresa le espera afuera con una receta de nieve honesta.

## SABOR CEREZA

**Personaje:** Manzanuela · **Decisiones:** 159 · **Nodo final:** `f_venganza`

**Secuencia de números:**

```
2 4 3 4 4 1 2 2 4 1 3 3 3 2 2 2 2 1 2 3 2 3 2 2 1 3 2 2 3 2 1 5 4 3 3 3 3 3 1 2 1 4 3 3 2 2 2 1 2 2 1 1 3 2 2 1 1 2 3 1 1 1 2 4 2 1 5 3 1 3 2 2 4 2 2 1 2 1 4 2 1 1 4 2 3 3 1 2 4 3 2 3 4 3 2 2 1 1 2 1 2 3 1 3 5 2 2 4 2 1 1 4 3 3 2 2 1 2 3 3 1 2 2 2 2 1 4 1 1 2 3 2 3 5 4 1 3 1 1 3 3 2 2 4 3 2 1 2 1 4 3 1 2 1 2 4 2 2 2 1
```

**Pasos que requieren C en la interfaz:** 2, 4, 5, 13, 26, 29, 32, 33, 42, 53, 64, 67, 70, 73, 79, 83, 89, 93, 105, 112, 127, 134, 135, 144, 150, 156.

> FINAL: SABOR CEREZA. Manzanuela recupera la nevería. El nuevo sabor del mes es cereza. Nada cambió: solo quién está del otro lado del hielo.

## DOBLE SABOR

**Personaje:** Naranjo · **Decisiones:** 155 · **Nodo final:** `f_congelado`

**Secuencia de números:**

```
4 3 2 3 1 1 2 2 3 1 2 2 4 2 3 4 1 1 2 1 1 1 1 2 2 1 3 3 1 1 1 2 3 1 3 2 2 1 1 3 2 3 3 1 2 1 2 3 2 2 1 2 2 3 3 3 3 3 1 1 2 2 4 2 1 3 3 5 2 3 2 1 3 3 4 1 3 2 1 4 4 3 1 3 3 3 1 2 3 4 1 1 4 3 2 2 1 1 3 4 2 2 1 1 4 1 1 2 2 3 3 1 4 1 4 4 2 1 1 3 1 5 1 1 2 1 1 1 4 1 4 3 2 2 3 3 2 2 4 2 3 3 2 2 3 3 2 3 3 1 1 3 1 1 2 3
```

**Pasos que requieren C en la interfaz:** 2, 13, 16, 28, 57, 58, 63, 68, 75, 77, 80, 81, 84, 85, 86, 90, 93, 100, 105, 113, 115, 116, 122, 129, 131, 139.

> FINAL: DOBLE SABOR. Cereza y Naranjo quedan congelados juntos. Años después, alguien encuentra el congelador y prueba la escarcha...

## SOCIOS OTRA VEZ

**Personaje:** Manzanuela · **Decisiones:** 155 · **Nodo final:** `f_socios`

**Secuencia de números:**

```
2 4 3 3 2 4 4 4 3 4 2 1 3 2 2 2 4 3 3 1 2 1 1 3 3 1 3 1 2 3 3 5 6 3 3 1 3 1 4 4 4 1 2 1 3 3 3 3 1 2 6 4 1 3 1 2 2 5 4 4 1 2 3 3 2 1 1 3 3 2 3 5 5 1 3 1 3 3 4 2 2 2 1 3 4 4 3 1 4 2 2 4 4 3 2 2 2 3 3 2 2 4 5 1 1 2 3 1 2 3 2 2 3 3 3 2 3 4 2 4 2 5 3 1 4 3 2 2 1 3 3 2 3 2 3 2 2 3 1 3 3 3 1 4 4 5 1 3 1 2 2 4 1 3 2 3
```

**Pasos que requieren C en la interfaz:** 2, 6, 7, 8, 13, 17, 32, 33, 40, 41, 51, 58, 59, 60, 72, 73, 79, 85, 86, 89, 92, 93, 102, 103, 118, 120, 122, 125, 144, 145, 146, 152, 154.

> FINAL: SOCIOS OTRA VEZ. Manzanuela y Cereza se reparten el negocio. Ninguno de los dos vuelve a dormir tranquilo: cada uno sabe de lo que el otro es capaz.

## EL RETIRO

**Personaje:** Melonie · **Decisiones:** 56 · **Nodo final:** `f_retiro`

**Secuencia de números:**

```
3 1 1 1 3 1 3 3 2 3 1 3 2 4 4 2 5 4 5 2 1 1 2 4 2 2 2 3 1 3 1 2 1 1 2 3 1 1 5 3 2 4 4 3 3 2 2 2 2 3 4 3 1 2 2 2 2
```

**Pasos que requieren C en la interfaz:** 12, 14, 15, 17, 18, 19, 24, 36, 39, 43, 50, 51, 52.

> FINAL: EL RETIRO. Melonie vive en una playa lejos de Frutilandia. No vende nada y no congela a nadie.

## EL IMPERIO HELADO

**Personaje:** Naranjo · **Decisiones:** 155 · **Nodo final:** `f_imperio`

**Secuencia de números:**

```
4 1 1 1 2 2 1 1 1 3 2 2 1 3 2 3 3 4 3 3 1 2 2 2 1 3 6 5 4 1 3 2 4 4 1 2 2 2 3 2 2 2 1 2 1 1 1 3 1 1 2 3 2 1 1 1 2 1 1 2 3 3 3 4 3 1 2 3 1 2 3 3 2 3 4 4 3 4 1 2 4 2 1 4 2 2 1 2 3 1 2 1 1 2 1 2 2 4 3 2 2 1 3 1 4 1 4 2 4 3 2 3 1 1 1 2 3 2 2 2 1 3 3 3 4 2 1 2 2 1 6 3 4 1 2 3 2 4 3 3 2 3 4 3 1 3 2 3 1 2 1 5 4 2 1 2
```

**Pasos que requieren C en la interfaz:** 10, 18, 27, 28, 29, 33, 34, 63, 64, 65, 75, 76, 78, 81, 84, 98, 105, 107, 109, 131, 133, 138, 143, 146, 148, 152, 153.

> FINAL: EL IMPERIO HELADO. Nieves Naranjo tiene mil sucursales. Frutilandia está cada vez más vacía y nadie se atreve a preguntar por qué.

## TRIUNFO LIMPIO

**Personaje:** Naranjo · **Decisiones:** 150 · **Nodo final:** `f_triunfo_limpio`

**Secuencia de números:**

```
4 1 1 4 2 1 3 2 1 1 2 1 2 1 1 3 3 3 4 4 2 2 1 2 1 4 5 4 2 1 1 1 4 5 2 4 3 2 1 3 3 2 2 2 2 3 2 1 1 1 1 3 1 1 1 1 4 2 2 3 3 4 3 3 1 1 2 4 1 4 1 3 2 3 3 1 2 5 1 4 4 3 2 4 3 1 2 4 1 2 2 1 1 1 2 2 1 1 2 1 2 4 1 3 3 3 1 1 3 2 3 5 1 2 1 3 2 2 1 2 3 1 1 4 2 2 2 1 1 3 2 2 2 1 3 2 1 4 2 1 3 1 3 2 3 2 2 2 1 1 1
```

**Pasos que requieren C en la interfaz:** 4, 19, 20, 26, 27, 28, 33, 34, 36, 57, 62, 68, 70, 78, 80, 81, 84, 88, 102, 112, 138, 141, 143, 145.

> FINAL: TRIUNFO LIMPIO. Naranjo se vuelve la fruta más rica de Frutilandia con un sabor que no le cuesta la libertad a nadie. El Crono-3000 termina en un museo.

## SÁLVESE QUIEN PUEDA

**Personaje:** Melonie · **Decisiones:** 107 · **Nodo final:** `f_z_huida`

**Secuencia de números:**

```
3 1 2 2 3 1 1 2 2 2 3 1 1 4 2 1 1 3 2 1 4 1 3 2 2 2 2 3 4 2 3 6 3 2 4 2 4 4 1 5 1 2 2 1 3 5 3 2 3 4 4 4 1 3 2 1 2 1 1 1 2 2 3 3 1 3 1 2 2 3 2 1 1 4 2 2 3 4 4 4 2 3 2 2 1 2 4 3 2 2 1 2 3 3 4 1 1 3 3 1 2 2 1 1 3 4 2 3
```

**Pasos que requieren C en la interfaz:** 11, 14, 21, 29, 32, 35, 37, 38, 40, 46, 50, 51, 52, 74, 78, 79, 80, 87, 95, 106.

> FINAL: SÁLVESE QUIEN PUEDA. Melonie escapa en el camión. Por el retrovisor, Frutilandia se cubre de escarcha.

## FRUTILANDIA BAJO CERO

**Personaje:** Cocardo · **Decisiones:** 139 · **Nodo final:** `f_z_hielo`

**Secuencia de números:**

```
1 4 3 3 2 4 1 3 4 3 4 2 1 2 4 3 2 3 2 1 2 1 3 4 1 1 1 3 3 1 1 4 2 1 4 2 5 3 5 2 1 3 2 5 1 4 4 4 2 2 1 3 1 2 3 3 3 6 4 3 1 3 1 3 3 3 1 1 2 2 1 1 2 4 1 4 2 1 5 2 2 1 3 1 4 3 4 3 1 4 3 2 2 3 4 4 4 2 2 2 3 2 2 2 2 1 3 2 2 2 1 5 1 1 1 2 2 1 3 6 3 1 2 4 2 3 3 4 2 4 3 1 2 3 4 3 1 2 3 2
```

**Pasos que requieren C en la interfaz:** 2, 6, 9, 11, 15, 24, 28, 29, 32, 35, 37, 39, 44, 46, 47, 48, 58, 66, 74, 76, 79, 85, 87, 90, 95, 96, 97, 101, 112, 120, 128, 130, 135.

> FINAL: FRUTILANDIA BAJO CERO. El pueblo entero queda congelado, frutombis incluidos. Cocardo es la única fruta despierta en un pueblo de estatuas.

## EL HÉROE

**Personaje:** Cocardo · **Decisiones:** 126 · **Nodo final:** `f_z_heroe`

**Secuencia de números:**

```
1 1 2 2 3 6 2 4 1 1 1 3 3 1 4 3 5 1 5 2 1 4 2 3 1 2 1 2 1 1 3 1 2 4 1 4 1 1 3 3 2 2 4 3 4 1 3 3 2 1 1 3 2 1 2 2 1 1 3 2 2 2 1 2 1 2 4 2 1 1 2 3 1 3 2 4 1 2 1 4 1 3 3 4 4 2 3 2 2 2 4 4 3 2 2 3 3 2 3 2 1 3 1 1 4 1 1 1 3 1 2 4 1 4 4 1 2 2 1 2 2 1 3 3 1 1 3
```

**Pasos que requieren C en la interfaz:** 6, 8, 15, 17, 19, 22, 31, 34, 43, 45, 67, 76, 80, 84, 85, 87, 91, 92, 105, 114, 115.

> FINAL: EL HÉROE. Cocardo aleja a la horda y le da tiempo a Piñón de encender la caldera. El pueblo se salva y le levanta una estatua.

## NIEVE FRUTOMBI

**Personaje:** Melonie · **Decisiones:** 129 · **Nodo final:** `f_z_negocio`

**Secuencia de números:**

```
3 3 1 2 1 4 3 1 4 2 3 1 2 1 3 3 1 2 1 1 2 2 1 4 1 3 3 2 3 4 3 2 2 4 3 1 5 2 5 4 3 2 1 1 1 5 1 4 3 4 1 3 2 1 1 2 2 2 1 2 2 2 2 1 2 3 2 2 2 3 3 1 3 1 3 4 2 4 3 3 4 1 1 1 3 4 3 1 2 4 3 4 3 3 1 3 3 3 2 3 3 1 2 2 1 3 2 1 2 1 2 1 2 1 3 2 3 2 1 1 2 2 3 1 1 2 3 2 3 3
```

**Pasos que requieren C en la interfaz:** 9, 24, 26, 27, 30, 34, 37, 39, 40, 46, 48, 50, 76, 78, 81, 86, 90, 92.

> FINAL: NIEVE FRUTOMBI. Las frutas donan su escarcha por voluntad propia y cobran regalías. Es el primer negocio honesto de Melonie.

## LA RECETA

**Personaje:** Manzanuela · **Decisiones:** 122 · **Nodo final:** `f_v_legal`

**Secuencia de números:**

```
2 4 4 2 2 4 1 2 1 1 4 2 1 2 4 2 3 1 1 1 2 2 2 3 2 2 1 2 2 1 1 4 1 3 1 2 4 3 3 2 1 2 1 1 5 3 3 1 4 1 2 2 1 3 5 4 2 1 1 1 1 2 3 3 2 1 3 3 2 3 1 1 4 2 4 2 2 3 4 3 2 4 2 1 4 1 1 4 4 2 2 2 1 2 2 4 3 4 1 2 2 1 3 1 3 4 3 3 1 2 1 4 2 4 1 6 1 3 2 2 1 1 2
```

**Pasos que requieren C en la interfaz:** 2, 3, 6, 11, 15, 32, 37, 45, 49, 55, 56, 67, 68, 73, 75, 79, 82, 85, 88, 89, 96, 98, 106, 112, 116.

> FINAL: LA RECETA. Tu yo del pasado abre una nevería honesta. Nunca hay congelador ni víctimas. Tú te desvaneces sonriendo: esa versión de ti ya no hace falta.

## FUERA DE TIEMPO

**Personaje:** Melonie · **Decisiones:** 116 · **Nodo final:** `f_v_pasado`

**Secuencia de números:**

```
3 2 2 3 1 2 3 1 2 1 2 4 2 3 3 2 1 2 2 1 1 1 4 1 4 1 4 2 4 3 1 2 2 3 2 2 2 2 2 2 3 1 2 1 1 1 1 2 3 2 2 2 1 3 2 2 1 1 3 4 3 1 1 2 4 3 4 3 5 3 2 1 1 3 1 4 4 4 2 4 4 1 3 2 2 4 1 2 2 2 2 4 2 3 1 4 3 1 2 4 4 2 1 1 2 2 1 1 1 1 3 3 2 2 1 1 2
```

**Pasos que requieren C en la interfaz:** 12, 23, 25, 27, 29, 60, 65, 67, 69, 70, 76, 77, 78, 80, 81, 86, 92, 96, 100, 101.

> FINAL: FUERA DE TIEMPO. Melonie se queda en el pasado y se vuelve un recuerdo borroso que nadie sabe ubicar.

## SEGUNDA OPORTUNIDAD

**Personaje:** Naranjo · **Decisiones:** 128 · **Nodo final:** `f_v_reinicio`

**Secuencia de números:**

```
4 3 1 1 2 4 2 2 3 1 2 1 3 4 2 2 1 3 3 1 2 1 1 1 4 2 3 1 1 4 1 1 4 4 4 3 2 4 1 5 5 1 1 2 1 1 2 4 1 5 4 1 4 4 1 4 3 2 2 2 3 1 1 1 1 1 2 2 2 1 3 2 4 3 4 4 2 2 4 4 3 3 1 1 1 3 3 2 1 4 1 4 3 4 1 2 4 3 1 1 2 2 4 2 2 1 1 3 2 3 1 2 2 1 4 3 3 1 3 3 1 3 5 3 1 1 3 2 1
```

**Pasos que requieren C en la interfaz:** 2, 6, 14, 25, 27, 30, 33, 34, 35, 38, 40, 41, 48, 50, 51, 53, 54, 56, 71, 73, 75, 76, 79, 80, 87, 90, 92, 94, 97, 103, 115, 123.

> FINAL: SEGUNDA OPORTUNIDAD. Fresa no cae. Te mira raro y dice: «Tu nieve sigue siendo una estafa». Es lo más bonito que has oído.

## NEGOCIO REDONDO

**Personaje:** Cocardo · **Decisiones:** 52 · **Nodo final:** `f_g_exito`

**Secuencia de números:**

```
1 4 4 1 3 4 4 3 4 3 5 2 2 3 2 1 3 2 3 1 1 3 4 1 2 2 2 3 3 1 3 2 2 3 2 1 1 1 4 1 4 3 2 3 1 2 5 2 2 2 4 1 1
```

**Pasos que requieren C en la interfaz:** 2, 3, 6, 7, 9, 11, 23, 29, 41, 47, 51.

> FINAL: NEGOCIO REDONDO. El nuevo local de Cocardo se llena todos los días. Sin fama ni millones, pero duerme de corrido.

## CIUDADANO EJEMPLAR

**Personaje:** Melonie · **Decisiones:** 55 · **Nodo final:** `f_g_heroe`

**Secuencia de números:**

```
3 4 2 1 1 3 4 3 1 3 3 1 3 2 3 3 3 3 3 4 5 4 1 1 3 2 1 2 1 1 4 2 1 1 2 1 2 1 2 4 1 1 4 3 2 3 4 4 4 2 3 2 1 2 2 3
```

**Pasos que requieren C en la interfaz:** 2, 10, 11, 13, 20, 21, 22, 31, 43, 47, 48, 49, 51.

> FINAL: CIUDADANO EJEMPLAR. Melonie pasa de casi villana del cuento a orgullo del pueblo.

## GAME OVER

**Personaje:** Naranjo · **Decisiones:** 140 · **Nodo final:** `game_over`

**Secuencia de números:**

```
4 1 2 2 1 5 5 2 3 3 2 1 2 4 1 3 1 3 1 4 2 4 3 1 4 2 3 1 1 1 3 2 2 2 5 3 1 2 5 3 2 3 1 3 1 2 2 3 1 2 1 3 2 1 2 1 1 3 3 3 2 4 1 2 4 1 3 5 6 2 2 1 3 2 1 1 2 2 2 3 1 1 3 1 3 3 1 1 2 2 5 2 4 1 2 2 2 1 1 4 4 1 1 2 3 3 4 3 1 4 3 4 4 1 5 3 4 2 1 1 2 2 2 4 1 3 3 1 2 3 3 3 2 2 3 4 3 1 3 3 2
```

**Pasos que requieren C en la interfaz:** 6, 7, 14, 20, 22, 25, 31, 35, 39, 62, 65, 68, 69, 86, 91, 93, 100, 101, 107, 112, 113, 115, 117, 124, 132, 136, 140.

> Naranjo se ha quedado sin vida. FIN DEL JUEGO.

## EL ORIGEN

**Personaje:** Manzanuela · **Decisiones:** 117 · **Nodo final:** `f_v_origen`

**Secuencia de números:**

```
2 1 2 4 3 2 2 4 3 1 2 3 2 4 3 2 1 2 3 3 2 1 3 1 3 3 1 4 2 1 2 1 2 2 2 2 1 3 2 2 1 2 1 1 1 3 3 3 1 1 3 1 2 3 3 3 1 2 3 2 2 5 4 2 4 2 4 3 3 4 2 4 4 1 2 4 1 1 2 1 3 2 1 3 3 4 4 2 2 1 2 5 4 2 4 1 1 4 3 4 3 3 3 3 1 1 3 1 4 3 3 3 4 1 4 3 1 4
```

**Pasos que requieren C en la interfaz:** 4, 8, 12, 14, 28, 56, 62, 65, 70, 72, 73, 76, 86, 87, 92, 93, 95, 98, 100, 113, 115.

> FINAL: EL ORIGEN. Sin su núcleo de estrella helada, el Crono-3000 se vuelve un congelador común. Nadie más volverá a quedar atrapado en él. Manzanuela abre una nevería normal, con hielo normal y frutas libres.

## EN VIVO

**Personaje:** Melonie · **Decisiones:** 139 · **Nodo final:** `f_confesion`

**Secuencia de números:**

```
3 1 3 3 3 1 2 3 2 2 3 1 4 2 2 3 2 2 1 2 1 2 2 2 2 3 2 2 5 3 2 1 1 3 1 1 3 1 1 3 2 4 4 3 2 1 3 3 1 2 1 1 2 3 3 1 2 2 3 1 4 3 5 3 1 1 1 3 3 1 1 2 4 1 1 2 4 2 4 2 2 2 2 2 2 3 1 2 2 4 1 2 3 2 1 3 2 4 3 4 1 4 2 1 3 3 4 3 3 3 3 1 1 3 4 2 1 2 1 1 1 3 1 1 3 5 3 3 1 1 2 2 1 1 2 2 1 1 2 3
```

**Pasos que requieren C en la interfaz:** 11, 13, 29, 42, 43, 61, 63, 73, 77, 79, 90, 98, 100, 107, 111, 126.

> FINAL: EN VIVO. Melonie confiesa todo frente a las cámaras. Las frutas son liberadas esa misma noche y Melonie va a prisión. Desde entonces, en Frutilandia nadie vota sin preguntar de dónde salen los sabores.

## CUENTAS PENDIENTES

**Personaje:** Cocardo · **Decisiones:** 155 · **Nodo final:** `f_deuda`

**Secuencia de números:**

```
1 2 3 4 2 2 1 1 2 2 2 4 1 4 4 4 4 4 2 4 1 4 2 1 3 4 4 4 1 3 1 1 2 2 1 1 2 2 1 4 5 2 2 1 5 1 4 2 2 3 4 4 3 3 4 2 2 1 3 3 4 3 3 1 2 1 2 3 2 3 3 1 5 2 2 2 1 3 3 2 3 1 4 3 4 3 4 2 4 1 2 3 1 1 1 2 1 1 2 2 1 3 2 1 2 4 4 4 2 1 3 1 2 3 1 1 1 6 1 3 2 3 2 3 1 3 1 1 1 1 2 2 3 3 1 2 2 2 2 1 3 4 2 1 3 1 5 2 2 3 2 4 1 1 2 5
```

**Pasos que requieren C en la interfaz:** 4, 12, 14, 15, 16, 17, 18, 20, 22, 26, 27, 28, 41, 45, 47, 51, 52, 55, 61, 73, 83, 85, 87, 89, 92, 106, 107, 108, 118, 122, 142, 147, 152, 156.

> FINAL: CUENTAS PENDIENTES. Don Mango nunca perdona una deuda. Nadie en Frutilandia volvió a saber de Cocardo.
