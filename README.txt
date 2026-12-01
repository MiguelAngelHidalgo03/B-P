BIGOTES & PLUMAS · V8
María (ratita) y Miguel Ángel (gorrión)

CÓMO ABRIR
Descomprime el ZIP completo. Mantén juntos todos los HTML, CSS, JS y la
carpeta animals. Abre index.html, preferiblemente con VS Code + Live Server.
No se necesitan Angular, Node.js ni servicios externos.

NOVEDADES
- Nombre nuevo, modos día/noche, navegación plegable, sin zoológico inferior
  ni textos de relleno. Mis libros está en Ocio y pareja y sigue siendo personal.
- Animación ambiental: nubes, partículas, colinas, aves y murciélagos nocturnos.
- Se conservan sin cambios los sprites de gorrión, paloma, ninfa y búho.
  Los otros dieciséis se han redibujado en un estilo de perfil, con cinco
  secuencias animadas de cuatro fotogramas por animal.
- Arrastra la mascota. Al soltarla, los animales terrestres caen, corren y
  descansan brevemente; las aves y el murciélago vuelan. Después siguen paseando.
- Cariñitos diarios por perfil; se conserva el historial acumulado. Las
  decoraciones no requieren desbloqueos. Casita personalizable con muebles,
  posición libre, tamaño, color de paredes y suelo, ventana y cuadro.
- Estudio: temporizador de duración libre, registro manual, historial,
  tareas para hoy/mañana/más adelante y pizarra de corcho con notas editables.
  Los minutos registrados se agregan en el calendario de María.
  El temporizador usa marcas de tiempo: si se cierra la web, sigue contando
  hasta el tiempo previsto, y se registra al volver a abrir. No mide la
  atención real. Se puede finalizar antes y guardar, o cancelar sin guardar.
- Logros, recompensas, repasos espaciados y simulacros ya no están en la UI.
  Sus registros antiguos no se borran del almacenamiento para evitar pérdidas.

DATOS Y PRIVACIDAD
Usa el mismo identificador localStorage que V3–V7. Para conservar datos,
reemplaza archivos en el mismo sitio/origen y navegador. Haz una copia de
seguridad antes. No hay sincronización entre dispositivos ni cuentas reales.
Los datos de finanzas de tu Excel siguen precargados; NO publiques el ZIP
ni el código en un repositorio público sin retirarlos. Las fotos y datos se
almacenan en el navegador; dependen de su espacio y configuración.

DISEÑO Y CRÉDITOS
Se ha tomado como referencia el método de revisión visual Unslop de Damir
Sokolovsky (heydamir), CC BY 4.0, https://github.com/heydamir/unslop.
No se ha instalado ni ejecutado el servicio externo Unslop AI.

PRUEBAS
Sintaxis JavaScript comprobada. En Chromium se han probado el temporizador,
notas, tareas para mañana, horas en calendario, cambio de mascota, gravedad,
vuelo, arrastre de muebles, cariñitos y menú plegable. Vistas de inicio sin
 desbordamiento horizontal a 320, 390, 768 y 1024 px. El entorno bloquea la
navegación a archivos locales y sitios de prueba, por lo que las pruebas se
realizaron con HTML, CSS y recursos incrustados y almacenamiento simulado.
No se han probado todos los formularios ni dispositivos físicos.


V9 — CHIBI PIXEL
- 20 especies, 9 hojas de 4 fotogramas por especie. Los 18 animales de referencia se han recortado y limpiado del diseño B; zorro y pollito son adaptaciones adicionales.
- De inicio aparecen Mochi y un gorrión; se pueden tener hasta 5 mascotas permanentes y una visita temporal. Pulsa una mascota para ver sus acciones, accesorios, cambiarla o gestionar el grupo. La casita tiene un acceso a Mis mascotas.
- Las visitas aleatorias se activan durante el día; también se pueden invitar manualmente. El modo noche o las 22:00–07:00 hacen que se duerman, salvo interacciones recientes.
- Arrastra y suelta con ratón o toque; las terrestres caen y corren, las voladoras revolotean. Accesorios y mascotas permanentes se guardan en localStorage.
- Mantiene datos y módulos de V8. Sin autenticación o sincronización entre dispositivos. No publicar los datos financieros personales.

V10 — BOSQUE DE ESTUDIO
- En María > Mi espacio > Estudio: temporizador libre o cronómetro (máximo 24 h), seis árboles pixel art originales, selección de asignatura y crecimiento visual.
- Cada sesión finalizada guarda un árbol y el tiempo de estudio; el calendario conserva el sistema previo de acumulación diaria. Terminar antes guarda el tiempo real y un árbol parcial. Abandonar deja un árbol marchito sin guardar minutos. Las sesiones manuales cuentan en el calendario y las estadísticas, sin generar árboles.
- Mi bosque: filtros hoy/semana/mes, contador de árboles, tiempo y sesiones, gráfico de los últimos 7 días e historial. Eliminar un árbol conserva las horas registradas.
- Concentración estricta opcional: una ausencia de la pestaña superior a 15 segundos antes de terminar la sesión marchita el árbol. Usa visibilitychange/pagehide y marcas temporales guardadas; no bloquea aplicaciones, no distingue bloqueo de pantalla de otras ausencias y no puede medir atención real. En modo normal el tiempo continúa hasta el límite previsto, incluso con la web cerrada; se consolida al regresar.
- Se ocultan las mascotas flotantes mientras está visible el estudio activo para reducir distracciones. Conserva tareas, pizarra, historial y el resto de V9.
- Inspiración funcional: Forest (https://www.forestapp.cc/). No usa su código, recursos ni servicios; no planta árboles reales ni se conecta a Forest.
- Pruebas V10: node --check; Chromium con recursos incrustados y localStorage simulado: inicio, finalización por plazo, recuperación al reabrir, cronómetro, ausencia estricta simulada y ancho a 320/390/768/1024 px. El entorno bloquea localhost y navegación de prueba; no se ha probado el comportamiento de suspensión en teléfonos físicos.

V11 · Pizarra y notificaciones
- Pizarra independiente en Mi espacio para cada perfil. Las notas previas de María se conservan; posición, tamaño, color y zoom se guardan en localStorage. Arrastra la cabecera para mover y la esquina inferior derecha para redimensionar. En móvil se puede desplazar el tablero con el dedo; Ver todo y 100% permiten recuperar la vista.
- Campana superior: bandeja de avisos, preferencias por perfil, hora diaria (09:00 por defecto), recordatorios propios y prueba de aviso. Las tareas, calendario/planes, fechas especiales, cuidados, tareas domésticas, buzón y final del temporizador generan avisos. Los avisos vencidos se comprueban al abrir o recuperar la web.
- Para notificaciones del sistema, servir desde HTTPS o localhost, conceder permiso y activar la preferencia del perfil. Incluye manifest y service worker para showNotification, no un servidor de push. En iOS puede ser necesario instalar la web en la pantalla de inicio. No se garantiza entrega a la hora exacta con la web cerrada o suspendida; las notificaciones remotas necesitan backend y push o una integración nativa. No hay sincronización entre dispositivos.
- Se han depurado los píxeles claros residuales de los contornos de las hojas de animación y se han conservado los diseños Chibi originales.
- No publicar datos financieros en repositorios públicos. Mantener el mismo origen del navegador para conservar el almacenamiento de versiones previas.

V12: contornos reconstruidos, paletas de sprites estabilizadas y posición visual redondeada al píxel; todos los animales, animaciones y datos se mantienen.
