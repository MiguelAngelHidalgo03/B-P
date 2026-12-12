# Bigotes & Plumas — expansión de la casa

## Instalación
Este ZIP es un parche, no un proyecto independiente. Se ha preparado sobre la V12 con los dos parches posteriores **PNG HD y pizarra** y **Chibi HD restaurado**. Haz una copia de tu carpeta de proyecto, descomprime el ZIP en la raíz (donde está `app.html`), sustituye los archivos y abre el proyecto en el mismo origen (host y puerto) que utilizabas antes. Ctrl+F5 para renovar la caché. Los archivos que no aparecen en el ZIP se conservan. Se recomienda Live Server/localhost.

La clave de almacenamiento local sigue siendo `nuestro-rincon-v3`. Los registros anteriores se conservan si abres la aplicación desde el mismo origen. La nueva rama `bp22` se inicializa de forma aditiva. Se han retirado los importes precargados del Excel del código para nuevas instalaciones; las inversiones ya guardadas no se modifican. Si cambias de origen, los datos no viajan automáticamente. No borres los datos del navegador. La copia de archivos no es una copia de localStorage.

## Funciones
- Inicio: casa de ocho habitaciones, navegación por habitaciones y por menú. Cada habitación tiene pared, suelo y decoración seleccionables. El selector Widgets es individual por perfil; el plano de casa siempre está visible.
- Vida en pareja: diario con imagen opcional, ubicación y coordenadas; mapa de recuerdos; estado emocional diario; misiones con confirmación de los dos; cita sorpresa; cápsulas con fecha. El álbum original se conserva. El mapa usa Leaflet y OpenStreetMap al abrirlo, necesita conexión y no se ha podido probar la carga de mapas en este entorno. Puedes introducir coordenadas manualmente y abrir cada ubicación incluso si no carga el mapa integrado.
- Economía: saldo común con 15 bellotitas de bienvenida; tareas +2, hábitos +1, estudio +1 cada 15 min hasta 8 por registro; misión según recompensa elegida. No se pagan de nuevo las tareas ya completadas antes de actualizar ni al reabrirlas. Los premios reales se canjean manualmente y no representan dinero real. Semillas, macetas nuevas, abono, comida favorita y algunas decoraciones cuestan bellotitas. Los cuidados básicos siguen siendo gratuitos.
- Jardín: seis macetas iniciales, hasta veinte; distribución mediante selector, colores, semillas, cuatro etapas, estaciones, riego, abono, recolección. El crecimiento se calcula por marcas temporales, incluso con la web cerrada. Sin riego se mantiene al 20 % del ritmo normal. No hay muerte de plantas ni mascotas por abandono.
- Mascotas: mismos PNG de 512 px por fotograma, con bordes recoloreados según cada especie, sin cambiar el canal alfa ni las dimensiones; personalidad que modifica sus acciones y frecuencia, favoritos, vínculo, cuidados, regalos, álbum de especies y mascota de estudio opcional. Se conservan las animaciones e interacciones anteriores; los nuevos eventos de regalos son locales y aleatorios. Los favoritos de juguetes y muebles se guardan, pero todavía no tienen un comportamiento visual específico para cada objeto.
- Sincronización local: evento `storage` y comprobación cada 10 segundos en pestañas del mismo navegador y origen. Se aplaza la recepción mientras hay un formulario o arrastre abierto. No resuelve ediciones concurrentes: última escritura gana. No hay servidor ni sincronización entre dispositivos aún.

## Estructura incremental
`app.js` conserva el motor anterior, la migración, la interfaz de la pizarra y el adaptador de módulos. No se ha reescrito todo de golpe para evitar romper las funcionalidades previas.
```
src/
  core/model.js             modelo, economía y catálogo de diseños
  modules/home/home.js      casa y widgets
  modules/couple/couple.js  diario, misiones, emociones, mapa, premios, citas
  modules/garden/garden.js  plantas y macetas
  modules/pets/pets.js      perfiles virtuales, regalos y colección
  modules/study/study.js    cálculos del temporizador y sesiones
  modules/finance/finance.js cálculos de ingresos, gastos y meses
  services/sync.js         transporte local
  styles/expansion.css     estilos de las funciones nuevas
animals/                   PNG HD, 200 archivos (720 fotogramas + 20 iconos)
tests/model.test.cjs       pruebas de lógica
```

El catálogo `BP.designs` contiene el paquete chibi y la ruta de sus sprites. No contiene otros diseños ni un selector de diez temas todavía. Para incorporarlos, habría que crear un paquete de imágenes, fondos y variables CSS por diseño, usando nombres y poses comunes. No acoplar los datos a un diseño visual.

## Próximo paso: Supabase
Mantener el frontend por módulos. Crear Auth, `profiles`, `households` y `household_members` con UUID; tablas individuales para tareas, estudio, finanzas y notas y tablas de hogar para recuerdos, plantas, mascotas, misiones y movimientos de bellotitas. Cada dato debe tener propietario y/o `household_id`. Aplicar RLS por pertenencia y permisos; notas, estados emocionales y finanzas privadas con políticas específicas. Las sorpresas y cápsulas sólo deberían entregarse al destinatario cuando se revelen. Las monedas requieren transacciones atómicas e idempotentes en el servidor (no confiar en los importes calculados por el navegador). Subir fotografías a Storage privado con rutas por hogar, evitar guardar base64 en PostgreSQL. Realtime y/o polling de cambios con control de conflictos, revisiones y marcas temporales del servidor. Migrar localStorage mediante importación explícita de los usuarios.

No hay credenciales, conexión a Supabase, autenticación ni garantías de privacidad en esta versión. Los perfiles María y Miguel Ángel son selectores locales; cualquiera con acceso al navegador puede ver los datos. No publicar los datos locales ni usar esta versión como un servicio público. Las futuras notificaciones push requieren un backend.

## Verificación
`node tests/model.test.cjs` ejecuta pruebas unitarias. Se ha probado la interfaz en Chromium con recursos incrustados y localStorage simulado: casa, decoración, widgets, diario, emociones, misión y premio, jardín, mascota, pizarra y vista de estudio, anchuras 320/390/768. La navegación HTTP real quedó bloqueada por el entorno; quedan pendientes la carga externa del mapa, pruebas de almacenamiento real entre pestañas, las notificaciones del sistema y dispositivos físicos.
