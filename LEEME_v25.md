# Bigotes & Plumas · V25 · Paisajes y mascotas

Parche incremental para V24. Haz una copia de tu carpeta y descomprime el ZIP en la raíz, conservando las rutas. No borres `animals/` ni el resto de los archivos anteriores. Recarga con Ctrl+F5. No requiere dependencias nuevas.

## Cambios
- Configuración: pulsar el avatar abre una cuadrícula de 20 especies; guardar para aplicar. Selección de seis paisajes por perfil, con previsualización de día/noche. Cuatro monedas PNG a elegir; el diseño de moneda es compartido, no cambia el saldo.
- Inicio: ocho animales en las ocho habitaciones, elegidos al entrar. Animación de pose con sprites existentes y nueva capa independiente; hucha de cerámica PNG.
- Fondo: doce PNG (día/noche), flora específica del ambiente, nubes, aleteo, mariposas, luciérnagas, peces y medusas. Respeta las opciones de tema y animación, y reduced-motion.
- Mascotas: acceso de gestión en el menú lateral, biblioteca de especies seleccionables, fichas compactas, menú de interacción reducido, 20 accesorios de firma y seis accesorios comunes con posiciones por especie. Se conserva una mascota principal y un máximo de cinco permanentes. Las personalidades cambian automáticamente cada tres días según la identidad del animal.
- Jardín: bosque compartido derivado de los registros Forest de ambos perfiles (árboles no marchitos); se muestran hasta 60 árboles recientes con sus especies y etapas y las macetas existentes. No duplica registros ni genera limones adicionales por el mismo árbol. El fondo aumenta la flora hasta un límite visual con el estudio.
- Se mantienen los archivos PNG de 512 px de las mascotas de V24: las tarjetas y selección usan las imágenes estáticas, y las poses emplean las tiras anteriores. No se ha realizado un nuevo redibujo de los 720 fotogramas. Los accesorios y la fauna del fondo son PNG nuevos.

## Datos y futuro
No cambia la clave local `nuestro-rincon-v3`. Los campos nuevos se inicializan sin borrar registros. No se modifica la pizarra, las finanzas ni sus permisos. Sigue siendo una demo local de dos perfiles; no incluye aún cuentas individuales, hogares familiares, Supabase, música ni minijuegos. Los escenarios están separados en un módulo, los activos no contienen recursos externos.

## Verificación
Sintaxis de los JS comprobada con Node. Pruebas de Chromium con HTML/CSS/JS incrustados, recursos interceptados y localStorage simulado: 8 animales de habitación, configuración de avatar/paisaje/moneda, adición desde menú y biblioteca, selección de accesorio, popup reducido, bosque con 19 registros válidos de dos perfiles excluyendo 1 marchito, 4 macetas, y configuración a 320/390/768 px sin desbordamiento. La navegación a localhost está bloqueada en el entorno de pruebas; pendiente validar instalación real en los dispositivos y todas las poses/accesorios individualmente.
