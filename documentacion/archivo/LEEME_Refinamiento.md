# Bigotes & Plumas — Refinamiento de la casa (v23)

Parche incremental para la versión **Casa y Jardín**. No es una instalación completa.

1. Haz una copia de la carpeta de tu proyecto y, si usas almacenamiento local, conserva el mismo origen del navegador (protocolo, dominio y puerto).
2. Extrae el ZIP en la raíz, donde están app.html y app.js. Conserva las carpetas existentes; acepta sustituir los archivos incluidos.
3. Abre index.html mediante tu servidor habitual (por ejemplo Live Server) y recarga con Ctrl+F5.

## Cambios
- Inicio: objetos clicables en las habitaciones, mascotas variables, sin saldo de moneda ni etiqueta de estación. La personalización de habitaciones se realiza en Nuestra casita.
- Opciones: nombres de ambos perfiles y de la casa, herramientas de estudio/trabajo/ambos por perfil, fondo animado, modo automático (día 07:00–22:00), visibilidad por apartado. Inicio y Opciones permanecen accesibles.
- Estado emocional: tarjeta diaria en el inicio con posibilidad de omitirla y sugerencia según el estado compartido de la pareja.
- Pizarra: varias pizarras por perfil con nombres y notas independientes, zoom mínimo calculado por el tamaño disponible; la pizarra previa aparece como Apuntes.
- Finanzas: separación personal ya existente, gastos comunes compartidos, semanas con intervalos reales lunes-domingo, controles numéricos sin flechas.
- Tienda: Limones (nombre provisional); se conserva el saldo anterior. Inventario de semillas, macetas, abono, premios para mascotas y decoraciones; uso desde jardín, mascotas y decoración. Las recompensas reales siguen disponibles.
- Iconos nuevos en assets/house (PNG), sin depender de un paquete de emojis de terceros. Los animales conservan sus PNG HD previos; se añaden movimientos corporales a las secuencias existentes.

## Limitaciones
- Persistencia local, sin autenticación ni sincronización entre móviles. Los perfiles no constituyen una barrera de seguridad. Supabase todavía no se conecta.
- El tema automático utiliza la hora local del dispositivo, no la hora solar. Pulsar el selector manual lo desactiva; se puede reactivar en Opciones.
- El fondo y las habitaciones conservan una representación 2D pixel art sencilla; no hay un motor de juego completo.
- Se han probado interacciones de la interfaz en Chromium con recursos incrustados y localStorage simulado, porque la navegación directa a un servidor local está bloqueada en el entorno de pruebas. No se han probado todos los flujos ni dispositivos físicos.
