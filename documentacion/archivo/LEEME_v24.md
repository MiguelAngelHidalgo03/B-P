# Bigotes & Plumas — Organización y casa (v24)

Parche incremental para la versión **Casa interactiva** anterior. No es una instalación independiente.

1. Haz una copia de la carpeta de la web y de los datos del navegador si son importantes.
2. Extrae este ZIP en la raíz (donde está `app.html`), conservando la estructura y aceptando sustituir los archivos.
3. Abre la web en el mismo origen/dirección que utilizabas antes y recarga con Ctrl+F5.

## Cambios
- `src/modules/experience/experience.js`: casa, editor por habitaciones, agenda, menú semanal, compras recurrentes, buzón, preferencias, avatares, monedas y migración local.
- `src/components/date24.js`: selector de fecha y mes, también fecha/hora.
- `src/styles/experience.css`: estilos y adaptación responsive.
- `assets/rooms/`: ilustraciones PNG nuevas para las habitaciones, ajustes y moneda.
- `app.js`, `app.html`: integración con las funciones anteriores. Los módulos de pareja, jardín y mascotas también se ajustan.

## Datos
Se mantiene la clave anterior de localStorage. La primera apertura convierte planes, fechas, aventuras, tareas domésticas, misiones y citas antiguas en eventos de la agenda. Los datos originales se conservan en sus colecciones anteriores, aunque ya no se muestran allí. Las decoraciones antiguas se trasladan cuando tienen equivalente; pueden requerir recolocación. Las compras de la casa desbloquean diseños de uso compartido; no se paga cada vez que se coloca un objeto comprado. La visita diaria y el estado diario dan 2 limones cada uno por perfil y fecha, una vez al día.

Las fichas y tareas de mascotas reales quedan ocultas, no se borran. Las mascotas virtuales se conservan. Los avatares del perfil son independientes de las mascotas ambulantes.

Los enlaces de Google Maps se guardan y se pueden abrir; los que contienen coordenadas compatibles se representan en el mapa. Los enlaces cortos no se expanden automáticamente para obtener las coordenadas. El mapa requiere conexión.

No se incluyen nuevos dibujos de los animales: se reutilizan los PNG anteriores, con tamaños más contenidos y movimientos de escena. Las acciones de habitación son animaciones sencillas de los sprites, no secuencias nuevas de cocina o lectura dibujadas fotograma a fotograma. Los minijuegos y actividades de relajación no se han implementado.

## Pruebas
Sintaxis JavaScript, pruebas existentes del modelo y flujos básicos en Chromium con recursos incrustados y almacenamiento simulado: casa, perfil, compra consecutiva, menú, agenda, decoración, acceso a pizarra, estado de pareja, misión y registro de enlace de mapas; móvil 390 px sin desbordamiento horizontal. No se ha probado la instalación en el navegador del usuario ni la sincronización entre dispositivos. No se conecta a Supabase.
