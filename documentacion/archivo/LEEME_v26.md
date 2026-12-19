# Bigotes & Plumas — V26

Parche incremental para una instalación que ya tenga aplicada la V25 y las actualizaciones anteriores. Copia esta estructura en la raíz del proyecto (donde está `app.html`), reemplaza los archivos y recarga con Ctrl+F5. Conserva una copia de la carpeta antes de actualizar. No borres el almacenamiento local ni cambies la ruta/origen de la web si quieres conservar los datos existentes. Se mantiene la clave `nuestro-rincon-v3`.

## Cambios
- El fondo elegido se aplica inmediatamente y se guarda por perfil, también en modo noche. Se resuelven las rutas desde el HTML y se evita que los estilos anteriores sobreescriban la imagen.
- Las tarjetas de configuración dejan de estirarse cuando se abre el selector de otro perfil. El acceso a Inicio también funciona desde Configuración.
- Ocho actores visibles, uno por habitación. En el editor hay un actor que pasea; se utilizan imágenes reales de los fotogramas, con respaldo estático si falla una hoja de animación.
- Gestor de mascotas y accesorios adaptados a todo el ancho del modal. Previsualización de accesorios sin radios encima del dibujo, y edición consecutiva de mascotas.
- Nuevas ilustraciones PNG para gorrión, agapornis, cobaya, pollito, hucha y cuatro limones sin cara. Los cuatro animales tienen nueve hojas de cuatro fotogramas a 512 × 512 por fotograma. Las animaciones nuevas se basan en transformaciones de las ilustraciones; no son nueve poses dibujadas individualmente. Los otros dieciséis animales no se han reemplazado.
- Jardín exterior diurno/nocturno con cerca, camino, césped, caseta y macetas interactivas. Conserva los cuidados, las semillas y el bosque de estudio.

## Verificación
Se ha comprobado en Chromium con recursos reales interceptados y almacenamiento simulado (el entorno bloquea navegación directa a archivos locales): fondo bosque/playa/mar en día y noche, ocho imágenes de habitación, editor, selector de perfil, altas y bajas de mascotas, selección y guardado de accesorios, seis macetas y apertura del formulario de plantación. En 390 px no se observó desplazamiento horizontal de la página del jardín. Se han ejecutado las pruebas de modelo existentes. Falta validar en la instalación real del usuario, y revisar individualmente todas las poses y accesorios.
