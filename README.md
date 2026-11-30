# Frutinovela: el secreto helado

Juego de decisiones en Python con interfaz de novela visual en Tkinter y arte pixel art.

Actualizado con la rama `historia` del repositorio: **330 escenas, 307 nodos de
decisión y 22 finales narrativos más la derrota**. Consulta `ACTUALIZACION.md`
para ver la procedencia, los cambios integrados y las verificaciones.

## Jugar

Instala la dependencia con `python -m pip install -r requirements.txt`.
Ejecuta `python interfaz.py` o abre `iniciar.bat` en Windows.
Tkinter viene incluido con el instalador habitual de Python para Windows.
Se necesita Python 3.10 o superior para el menú de consola con `match-case`.

Elige con los botones o con las teclas numéricas. Puedes reiniciar desde
«Nueva partida». El progreso se guarda automáticamente tras cada decisión y al
cerrar la ventana. Desde el menú puedes **Guardar partida** o **Continuar partida**.
Se utiliza una ranura en `partidas/partida.json`; comenzar otra partida y elegir
personaje sustituye esa ranura. Los archivos personales de `partidas/` no se suben a Git.
La versión de consola sigue disponible con `python juego.py`.

El menú gráfico incluye **Introducción** y **Finales desbloqueados**. Al terminar
una partida se registra el final en `partidas/finales_desbloqueados.json`, compartido
con la consola. La lista conserva los finales alcanzados aunque empieces otra partida.

## Ejecutable (Windows)

`Frutinovela.exe` abre el juego con doble clic sin instalar Python ni Pillow: trae
el intérprete, Tkinter y las 40 imágenes del juego en un solo archivo (unos 120 MB).
Al abrirse tarda unos segundos en desempacarse. La partida y los finales se guardan
en una carpeta `partidas/` junto al `.exe`.

Como el `.exe` no tiene firma digital, Windows puede mostrar «Windows protegió su PC»:
se abre con **Más información → Ejecutar de todas formas**. En equipos con
*Control inteligente de aplicaciones* activado, Windows lo bloquea; en ese caso se
juega con `iniciar.bat`.

Para generarlo de nuevo:

```
python -m pip install -r requirements.txt pyinstaller
python generar_exe.py
```

El resultado queda en `dist/Frutinovela.exe` (las carpetas `build/` y `dist/` no se
suben a Git). `recursos.py` hace que las mismas rutas funcionen con Python y con el `.exe`.

## Fondos

Los treinta y dos fondos activos están en `assets/pixel_art/fondos/`. Son escenarios reutilizables,
no una ilustración individual de cada decisión. `escenarios.py` asigna
los fondos a los nodos; puedes ampliar su diccionario sin editar la historia.
Los fondos cubren toda la ventana ajustando el encuadre; los personajes conservan
su proporción al redimensionar. Se utiliza escalado por vecino más cercano para
mantener los píxeles nítidos.
Los prompts de generación están en `assets/pixel_art/prompts.json` y
`assets/pixel_art/prompts-ampliacion.json` y
`assets/pixel_art/prompts-historia-ampliada.json`.
Las ilustraciones originales se conservan en `assets/fondos/`.

Además de mercado, nevería, sótano, prisión, pueblo congelado y túnel del tiempo,
hay fondos de callejón, almacén, tribunal, cocina de prisión, nevería nocturna,
caldera municipal, ciudad del futuro, Era de Hielo, playa y concurso gastronómico.
Cada uno aparece en sus nodos correspondientes, incluidos los desenlaces.

La historia ampliada incorpora fondos propios para taquería, karaoke, aguas frescas,
laboratorio, aldea de 1726, pista de 1986, museo y plaza de 2076, base de la
resistencia, iglesia refugio, ferretería, supermercado, vagón abandonado, huerto,
puente y restaurante. Estos dieciséis fondos se asignan a 57 escenas.

La interfaz utiliza el motor actualizado de `juego.py` y `personajes.py`.
La vida tiene un máximo por personaje y la energía se mantiene entre 0 y 100.
El dinero negativo es deuda con Don Mango; genera cobros tras varios turnos.
El agotamiento hace perder vida hasta recuperar suficiente energía.
Pagar una deuda reinicia sus contadores también durante los viajes temporales.
Las compras de fruta y recuerdos requieren saldo suficiente.

## Personajes ilustrados

Cocardo, Manzanuela, Melonie y Naranjo tienen ilustraciones con transparencia
en `assets/pixel_art/personajes/`. Los cuatro aparecen sobre el mercado en la selección;
durante la partida se muestra el protagonista elegido sobre cada escenario.
Los diseños mantienen la estética de los fondos y conservan sus proporciones
al cambiar el tamaño de la ventana. Los prompts están en
`assets/pixel_art/prompts.json`. Las versiones ilustradas originales siguen en
`assets/personajes/`.

## Expresiones y animaciones

Cada protagonista tiene su pose original y cuatro expresiones nuevas: alegría,
preocupación, miedo y determinación. Las hojas transparentes de cuatro celdas están
en `assets/pixel_art/personajes/expresiones/`; `arte_personajes.py` asigna la reacción
según la escena, la salud, la energía y las consecuencias de la decisión.

Los personajes entran con un movimiento suave, se mueven ligeramente en reposo y
reaccionan al daño o a una alegría. Una línea muestra la emoción y los cambios de
vida, monedas y energía. El texto aparece progresivamente: pulsa Espacio o haz
clic sobre el relato para completarlo. Puedes elegir otra decisión en cualquier
momento. Desmarca «Animaciones» para mostrar todo inmediatamente y detener el
movimiento; las expresiones siguen respondiendo a la historia.

Comprobaciones: `python verificar_interfaz.py` y `python verificar_dinamica.py`.

## Interfaz inmersiva

El juego abre maximizado, con el escenario de fondo y el relato y las decisiones
en una caja de diálogo inferior. Los personajes se sitúan sobre ella. Los cuadros
usan tonos de papel, madera y dorado que acompañan el arte pixel art.

Arriba se muestran iconos de vida, monedas y energía. Los primeros objetos de la
mochila aparecen como accesos pequeños; pasa el cursor para conocer sus nombres.
Abre la mochila con su icono o con **I** para ver todos los objetos y desplazarte
por la lista. Los iconos se dibujan en una cuadrícula de 16×16 en `iconos.py`.

**F11** alterna pantalla completa. **Esc** cierra primero la mochila o el menú,
sale de pantalla completa o abre el menú. Desde el menú puedes reiniciar y cambiar
la opción de animaciones. Las decisiones se eligen con sus números.

**C** o el icono de cama abre **Cuidados y trabajo**: comer, dormir, curarse o
trabajar según el lugar, los recursos y los tiempos de espera. Estas acciones usan
el motor y no avanzan la escena, aunque pueden provocar agotamiento o un cobro.
Durante redadas, persecuciones, juicios y otras escenas de peligro inmediato,
estas acciones se deshabilitan para mantener la coherencia de la historia.
Solo se pueden activar con sus números mientras su panel está abierto. Los eventos
de cobro y los finales no ofrecen acciones fijas. La interfaz muestra la vida
actual/máxima, el contador de decisiones y los avisos de deuda y agotamiento.

Las escenas usan los treinta y dos fondos por lugar; los nuevos negocios y épocas
tienen arte y títulos propios. Los cobros conservan el fondo del lugar al que regresarás.
Todos los objetos incorporados tienen un icono asignado en la mochila.

Comprobación adicional: `python verificar_inmersiva.py` verifica los 330 nodos
en una ventana de 960×640, indicadores, mochila, menú y pantalla completa.

`python verificar_actualizacion.py` comprueba las reglas nuevas y la correspondencia
entre las acciones del panel y el motor.
`python verificar_correcciones.py` comprueba los casos de deuda temporal, compras,
escenas urgentes y guardado/carga (incluidos archivos dañados y fallos de escritura).

## Rutas y evidencias de entrega

`docs/rutas.png` y `docs/rutas.pdf` contienen el esquema general recibido del equipo.
`docs/RUTAS.md` contiene las 23 rutas regeneradas para este motor integrado y aclara
qué pasos requieren abrir el panel C. `docs/rutas.json` permite reproducirlas de
forma automática. `python generar_rutas.py` actualiza las secuencias y
`python verificar_entrega.py` comprueba que cada una llegue al final indicado.

La referencia de estructuras de programación y criterios de evaluación está en
`docs/README_CONSOLA.md`. El archivo de exclusiones de Git es `.gitignore` y protege
partidas, finales personales y archivos temporales.
