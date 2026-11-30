# Arte activo en pixel art

Variantes generadas con `image_gen`, usando las ilustraciones originales
como referencias para conservar personajes, lugares, accesorios y colores.

- `fondos/`: treinta y dos escenarios, incluidos mercado, nevería, sótano, prisión,
  Frutilandia congelada, túnel del tiempo, callejón, almacén, tribunal, cocina de
  prisión, nevería nocturna, caldera, futuro, Era de Hielo, playa y concurso.
  La ampliación añade taquería, karaoke, aguas frescas, laboratorio, aldea de 1726,
  pista de 1986, museo y plaza de 2076, base de resistencia, iglesia refugio,
  ferretería, supermercado, vagón abandonado, huerto, puente y restaurante.
- `personajes/`: Cocardo, Manzanuela, Melonie y Naranjo, con transparencia.
- `prompts.json`: instrucciones exactas empleadas para cada variante.
- `prompts-ampliacion.json`: instrucciones de los diez escenarios adicionales.
- `prompts-historia-ampliada.json`: instrucciones y referencias de los dieciséis
  fondos propios para los lugares de la rama `historia`.
- `preview/`: láminas para revisar los fondos, personajes y una comparación de estilos.

El juego usa estos fondos y protagonistas por defecto. Los PNG generados se
conservan completos; tanto el juego como las láminas de presentación usan escalado
por vecino más cercano para mantener los píxeles nítidos. Las ilustraciones
originales se conservan en las carpetas hermanas `assets/fondos/` y
`assets/personajes/`.
