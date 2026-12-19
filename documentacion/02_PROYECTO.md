# Bigotes & Plumas — mapa del proyecto y arquitectura

**Revisado:** 15 de diciembre de 2026 · V61. Leer también `01_CAMBIOS.md` y `03_DISENO.md`. Actualizar los tres documentos en cada parche según el protocolo de cambios.

## Qué es

Organizador cotidiano modular con una casa interactiva cozy, mascotas animadas, calendario, estudio, tareas, finanzas personales/compartidas y vida compartida. Primera instalación para María y Miguel Ángel. El producto no debe quedar ligado para siempre a dos personas ni a una pareja romántica: futuro modo individual, pareja, familias, padres/hijos, amistades y compañeros de piso. Todos los módulos son opcionales; evitar duplicar funciones o dificultar el uso inicial.

**Tecnología actual:** HTML, CSS y JavaScript clásico (scripts ordenados en HTML y namespace `window.BP`), sin compilación. Se abre desde `index.html` → `app.html`; servidor local estático recomendado para pruebas. El usuario también lo abre como `file://`, así que no introducir imports ESM o fetch local sin prever una transición. Leaflet/OSM para mapa requiere conexión. PWA inicial con `manifest.webmanifest`, `sw.js` e iconos. No hay Angular ni Node como backend; Node solo para pruebas. Supabase y posible Tauri/Rust son planes, no implementaciones.

## Mapa de archivos real de V28 (basado en ByP.zip)

```text
Bigotes-Plumas/
├── index.html / app.html        # entrada y shell; rutas estables
├── manifest.webmanifest / sw.js / icon-192.png / icon-512.png
├── README.md / .gitignore
├── src/
│   ├── core/
│   │   ├── model.js             # modelo BP, economía, plantas, catálogo
│   │   ├── utils.js             # fechas, formato, escape HTML, IDs
│   │   └── runtime.js           # antes app.js: UI, estado, render, acciones y compatibilidad
│   ├── components/
│   │   ├── icons.js             # iconos propios
│   │   └── date24.js            # selector de fecha
│   ├── modules/
│   │   ├── home/home.js         # widgets y casa, primera capa
│   │   ├── experience/experience.js # casa actual, editor, configuración, agenda, compra y menú
│   │   ├── nature/nature.js     # paisaje, avatares, mascotas, vestidor, bosque
│   │   ├── garden/garden.js     # plantas y jardín
│   │   ├── pets/pets.js         # cuidados, personalidad, economía/regalos
│   │   ├── study/study.js       # cálculos y segmentos de estudio
│   │   ├── finance/finance.js   # cálculos financieros
│   │   └── couple/couple.js     # diario, mensajes/estado, mapa y cápsulas
│   ├── services/
│   │   ├── art.js              # registro de recursos (Chibi)
│   │   ├── storage.js          # repositorio local, lectura y escritura
│   │   └── sync.js             # sincronización local entre pestañas
│   └── styles/
│       ├── legacy/             # 9 hojas anteriores activas, orden de carga conservado
│       ├── expansion.css / refinement.css / experience.css
│       └── nature.css / cozy27.css
├── assets/art/chibi/
│   ├── animals/{id}/portrait/idle.png
│   ├── animals/{id}/poses/{idle,walk,love,eat,play,sleep,special,drag,fly o flight}.png
│   ├── animals/{id}/accessories/signature.png
│   ├── accessories/common/     # 6 accesorios provisionales
│   ├── backgrounds/{escena}/{day,night,day-portrait,night-portrait}.png
│   ├── backgrounds/{flora,fauna,layers}/
│   ├── house/{objects,textures,decor}/
│   ├── garden/{plants,trees}/
│   ├── ui/
│   └── currency/
├── tools/                      # generadores PNG, auditoría y copia/restauración local
├── tests/                      # model, assets, storage, smoke28 y migración V26 → V28
└── documentacion/              # tres MD, referencias y archivo de migración
```

**Arte:** `BP.art.portrait(kind)`, `pose(kind,name)`, `landscape(scene,period,mobile)`, `object(key)`, `accessory(kind,key)`, `icon(key)`, `currency(n)`, `tree(key)`, `plant(n)`, `flora(key)`, `fauna(key)`, `layer(key)` y `href(path)` (versionado de caché). Los IDs guardados no se modifican. Para el próximo lote de animales sustituir archivos en estas rutas, no volver a crear una carpeta `animals/` en la raíz. Las seis especies voladoras usan `flight.png`; otras usan `fly.png` como compatibilidad de catálogo. Los 20 retratos y 180 hojas de poses siguen activos. Los objetos son PNG independientes; las habitaciones aún se componen con HTML y CSS, no hay una carpeta de imágenes de habitación terminadas.

**Código:** los módulos y los helpers ya tienen carpetas por responsabilidad. `runtime.js` conserva el núcleo histórico y las capas que todavía comparten cierres y variables; no se ha pretendido que toda la aplicación esté desacoplada. No retirar las hojas `legacy` sin pruebas de regresión. Mantener el orden de scripts de `app.html`, especialmente `art.js`, `utils.js` y `storage.js` antes de `runtime.js`. No usar imports que rompan la apertura local hasta decidir la migración técnica.

## Datos y propiedad

Clave local: `nuestro-rincon-v3`. `data.bp22` contiene el modelo ampliado. Perfiles todavía con IDs `maria` y `miguel` (nombres y avatar editables); no son usuarios autenticados. Finanzas personales separadas de gastos y compra compartidos. Cada pizarra tiene notas, posiciones, tamaños y zoom; cada perfil tiene varias pizarras. Agenda y vistas filtradas comparten eventos. No resetear `localStorage`, ni sustituir datos del usuario con ejemplos. Mantener el origen y ruta al instalar parches si se usa `file://`. El árbol de estudio usa registros de sesiones; el jardín usa timestamps y progresión sin muerte. Limones: registro/idempotencia, no saldo negativo; compra de decoración desbloquea el recurso de forma permanente. Ajustes de apariencia y menú por perfil.

`src/services/sync.js` solo sincroniza pestañas del mismo origen. No hace sincronización real entre móviles ni garantiza resolución de conflictos. Para producción, diseñar usuarios, hogares, miembros, invitaciones, permisos, RLS en cada tabla, almacenamiento de imágenes privado, movimientos de moneda idempotentes, control de concurrencia y migraciones de datos. No poner service-role key de Supabase en JavaScript público.

## Migración y próximos pasos técnicos

V28 ya migra el árbol de recursos y estilos; la lista de 333 movimientos y 22 exclusiones está en `archivo/migracion-v28.json`. No superponer V28 sobre la carpeta anterior. Extraer en una carpeta nueva o conservar la ruta exacta después de renombrar la antigua. No se entrega `.git` ni las notas ajenas al proyecto. Las notas históricas se conservan en `archivo/` y no se cargan en la web. El README explica la copia privada de localStorage y los scripts manuales `tools/exportar-datos.js` y `tools/importar-datos.js`.

Para seguir: extraer gradualmente controladores de navegación, formularios/modales y estado de `runtime.js` con pruebas antes/después; después separar la capa de datos compartidos del cliente local y diseñar el backend Supabase. Conservar siempre IDs de recursos y registros existentes. Si se hace un traslado masivo, entregar base completa; en cambios ordinarios, ZIP incremental y los tres MD actualizados.

## Pruebas y ejecución

- Abrir con Live Server o `python -m http.server 8000`; navegar a `http://localhost:8000/app.html`. Para notificaciones del sistema: localhost/HTTPS y permisos; push con web cerrada aún pendiente.
- `node tests/model.test.cjs` comprueba economía, plantas, finanzas, sesiones.
- `node tests/assets.test.cjs` comprueba existencia y dimensiones de PNG y rutas del registro de arte.
- `python tests/browser_smoke28.py` (Playwright + Chromium) es el arnés del entorno de pruebas; intercepta recursos e incrusta HTML, utiliza almacenamiento simulado, no prueba persistencia real ni dispositivos físicos. En Windows configurar `CHROMIUM_PATH`. `node tests/storage.test.cjs` comprueba la clave estable y lectura/escritura sin sobrescribir datos inválidos. `python tests/migration_v26_v28.py ruta/ByP.zip` reproduce la prueba de compatibilidad con el esquema V26, con datos ficticios.
- `python tools/audit_project.py` no modifica archivos, lista estructura y candidatos exactos por hash.
- `python tools/generate_landscapes.py`, `python tools/generate_house_textures.py`, `python tools/generate_flight.py` reproducen recursos de esta pasada; requieren Pillow, NumPy para paisajes. No ejecutar sobre arte aprobado posteriormente sin copia de seguridad y actualizar documentación.

Pruebas de regresión antes de cada entrega: 8 habitaciones y enlaces, cambio de perfil, cambio de tema/paisaje, mascotas y accesorios, agenda, compra, menú, pizarra, estudio, dinero/ahorro, jardín, permisos, 320/390/768/1920 px, datos existentes. Registrar lo que se pudo probar y lo que no.

## Actualización V29 — frontend, sin backend

- `src/styles/frontend29.css` se carga al final del orden de estilos en `app.html`. Define la capa común de interfaz y variables de los dos temas. No sustituir los estilos de módulos ni eliminar legacy sin pruebas.
- `BP.art` v29 invalida caché; las rutas, IDs y dimensiones de los sprites permanecen. Cuatro retratos y hojas de poses sustituidos; 36 hojas de 2048 × 512, cuatro fotogramas de 512 × 512. `tools/import_art_v29.py` reproduce el recorte y la animación intermedia desde `documentacion/referencias/animales-lote-a-v29.png` (Pillow, NumPy, SciPy). No ejecutarlo sobre arte posterior aprobado.
- Backend aplazado por decisión del usuario. Hosting previsto IONOS; la base de datos concreta se decidirá más adelante. Las referencias previas a Supabase son propuestas históricas, no una decisión nueva ni una integración existente. No introducir hosting, credenciales, SDK ni migraciones de datos en esta fase.
- Instalar V29 superponiendo únicamente el ZIP incremental sobre V28, no extraer como proyecto independiente. Mantener ruta/origen para conservar localStorage.

## Actualización V30 — segundo lote artístico

- `assets/art/chibi/animals/{cat,bear,sloth,owl}/portrait/idle.png` y nueve hojas de poses por especie actualizadas. Las dimensiones y la convención de nombres del registro se mantienen; búho usa `flight.png`.
- `tools/import_art_v30.py` reproduce las exportaciones del nuevo original `documentacion/referencias/animales-lote-b-v30.png`. Requiere Pillow, NumPy y SciPy. Solo modifica estas cuatro especies. Evitar ejecutar sobre poses finales posteriores.
- `BP.art.version = '30'` y la entrada de `art.js` en `app.html` invalidan las referencias de caché. Los scripts de runtime y la clave de almacenamiento no se modifican.
- Instalar el ZIP incremental sobre V29; no es una web independiente. Aplazados backend y hosting IONOS hasta decisión del usuario.
- `python tests/browser_smoke30.py` actualiza el smoke para seleccionar paisajes haciendo clic en la tarjeta visible (en vez de forzar el radio) y comprueba la URL del fondo cambiado. Utiliza el mismo entorno simulado; no sustituye pruebas de una instalación real.

## Actualización V31 — catálogo completo, primera pasada

- Se mantienen los veinte IDs y el contrato de `BP.art`. Se sustituyen `portrait/idle.png` y nueve hojas de poses por especie exclusivamente en `assets/art/chibi/animals/{penguin,croc,frog,salamander,crab,bat,bunny,fox}/`. Murciélago usa `poses/flight.png`; las demás especies de este lote conservan `poses/fly.png` como compatibilidad de catálogo.
- `tools/import_art_v31.py` (Pillow, NumPy, SciPy) utiliza las dos láminas C/D conservadas en `documentacion/referencias/`. Puede recibir IDs como argumentos para importar solo especies concretas. No ejecutarlo sobre nuevos masters o poses aprobadas sin copia previa. Las cuatro últimas especies vienen de un catálogo con menor resolución efectiva; la exportación normalizada no inventa información visual.
- `src/services/art.js` v31 y `app.html` invalidan caché del arte. No se modifica la persistencia, los módulos de funcionalidad, el diseño V29 ni la infraestructura. El ZIP incremental debe instalarse sobre V30 manteniendo el origen/ruta del proyecto.
- Comprobación reproducible: `node tests/assets.test.cjs`, `node tests/model.test.cjs`, `node tests/storage.test.cjs`, `python tests/browser_smoke30.py`. El smoke es simulado y omite mapa externo; no sustituye pruebas de integración real.
- Próxima fase: hojas de poses dibujadas individualmente, respetando rutas y dimensiones de atlas y ajustando anclajes; no sustituir acciones por balanceos como solución definitiva. Continuar con muebles y habitaciones editables por capas. Hosting previsto IONOS, backend aún no decidido ni conectado.


## Actualización V32 — poses de descanso

- `assets/art/chibi/animals/{rat,bird,cat,dog}/poses/sleep.png` y `assets/art/chibi/animals/cat/poses/special.png` contienen las primeras posturas de sueño originales. Se mantiene el contrato de cuatro fotogramas de 512 × 512 por atlas, rutas e IDs estables. El retrato permanece independiente.
- `tools/import_rest_v32.py` reproduce las cinco hojas desde `documentacion/referencias/poses-descanso-v32.png` (Pillow, NumPy, SciPy). Recorte transparente, respiración sutil y base del dibujo en y=478. No sobrescribir poses nuevas con los importadores de V29–V31.
- `src/styles/motion32.css` es una capa posterior a `frontend29.css`. `src/modules/experience/experience.js` prioriza dos especies distintas entre las que tienen nueva postura de sueño para salón y dormitorio; las restantes habitaciones conservan selección aleatoria. Las mascotas ambulantes y el gato usan el mismo motor y rutas. La nueva postura no cambia el modelo persistente.
- `BP.art.version='32'`, entradas HTML versionadas; `tests/browser_sleep32.py` verifica las poses en el DOM, la animación y la interacción del gato a través del gestor. `tests/browser_smoke30.py` sigue comprobando regresiones. Pruebas simuladas, no dispositivos reales.
- Instalar sobre V31 manteniendo ruta/origen. No hay migración de datos. Backend/hosting IONOS aplazados. Siguiente: completar posturas de sueño y dibujar secuencias originales de locomoción, vuelo y acciones específicas, después casa, fondos, jardín y accesorios.


## Actualización V33 — segundo lote de descanso

- Cuatro atlas sustituidos en `assets/art/chibi/animals/{pigeon,cockatiel,lovebird,guinea}/poses/sleep.png`. Se conserva el contrato de 2048 × 512 y los retratos/otros atlas existentes. El importador `tools/import_rest_v33.py` usa `documentacion/referencias/poses-descanso-v33.png`, con Pillow, NumPy y SciPy, y solo modifica esos cuatro atlas. No ejecutar importadores antiguos sobre poses nuevas.
- `BP.art.version='33'` y `BP.art.restingKinds` (lista inmutable de ocho especies) sirven para invalidar caché y centralizar el conjunto de ilustraciones de descanso ya completadas. `src/modules/experience/experience.js` usa la lista para la selección aleatoria de salón y dormitorio. `src/styles/motion32.css` (ahora versionada a 33 en HTML) amplía la capa de respiración a las cuatro nuevas especies. No se cambia el runtime ni los datos persistidos.
- `tests/browser_sleep33.py` sustituye al test específico de V32 para esta versión; usa hooks internos de prueba y almacenamiento simulado, sin alterar el runtime real. Mantener el smoke de V30 y los tests Node de recursos, modelo y almacenamiento. No se introduce dependencia nueva.
- Instalar sobre V32. Hosting IONOS y base de datos aplazados; arquitectura y mapa del proyecto sin otros cambios.

## Actualización V34 — tercer lote de descanso

- `assets/art/chibi/animals/{bear,sloth,bunny,fox}/poses/sleep.png`: atlas RGBA 2048 × 512 con cuatro fotogramas de 512 × 512 y anclaje y=478. Los retratos y otras hojas permanecen intactos.
- `tools/import_rest_v34.py` reproduce las cuatro hojas desde `documentacion/referencias/poses-descanso-v34.png` (Pillow, NumPy y SciPy). La fuente tiene cuadrícula incorporada; el importador segmenta el fondo por cromaticidad y componente conectado, y limpia el borde. No aplicar a otras especies sin revisar la segmentación.
- `BP.art.version='34'`, `BP.art.restingKinds` contiene doce IDs; `experience.js` ya consume el registro, por lo que no necesita cambios. `motion32.css` amplía selectores de respiración y evita doble animación. HTML versiona ambos recursos. Sin cambios del runtime ni persistencia.
- `tests/browser_sleep34.py` verifica las cuatro incorporaciones, habitaciones, movimiento reducido y accesorios. Smoke V30 y tests Node siguen vigentes. Instalar el ZIP sobre V33; no es una aplicación independiente. Backend y hosting pendientes.

## Actualización V35 — cuarto lote de descanso (2026-12-15)

- Cuatro atlas sustituidos en `assets/art/chibi/animals/{owl,penguin,croc,frog}/poses/sleep.png`. Contrato RGBA 2048 × 512, cuatro fotogramas de 512 × 512, contacto inferior y=478. Los retratos y las otras acciones permanecen intactos.
- `tools/import_rest_v35.py` utiliza `documentacion/referencias/poses-descanso-v35.png` y Pillow, NumPy y SciPy. Las cajas de recorte se ajustan a la fuente para no cortar al cocodrilo. Filtra los componentes de alfa periféricos y genera respiración a partir de cada pose. No necesita dependencias nuevas en la web.
- `BP.art.version='35'` y `BP.art.restingKinds` (16 IDs). `src/modules/experience/experience.js` consume automáticamente el catálogo ampliado. `src/styles/motion32.css` evita doble respiración en las especies nuevas y `app.html` invalida caché de registro y estilos. Sin cambios del runtime ni persistencia.
- `tests/browser_sleep35.py` verifica las cuatro incorporaciones con hooks exclusivos del entorno de prueba. Smoke V30 y tests Node vigentes. Instalar ZIP incremental sobre V34, mantener origen y copia previa. IONOS y backend sin cambios.

## Actualización V36 — catálogo de descanso completo (2026-12-15)

- Cuatro atlas sustituidos en `assets/art/chibi/animals/{salamander,crab,bat,chick}/poses/sleep.png`: RGBA 2048 × 512, cuatro celdas de 512 × 512, contacto inferior y=478. Retratos y otras acciones sin cambios.
- `tools/import_rest_v36.py` reproduce los atlas desde `documentacion/referencias/poses-descanso-v36.png` con Pillow, NumPy y SciPy. El proceso aísla el componente principal de cada cuadrante y genera respiración con anclaje fijo. No agrega dependencias al navegador.
- `BP.art.version='36'`, `BP.art.restingKinds` contiene las 20 especies. El selector existente en `experience.js` ya consume el registro, sin necesidad de modificar ese módulo. `motion32.css` desactiva la doble animación y define 3,6 s de ciclo; `app.html` invalida la caché del registro y CSS. No se altera el runtime ni persistencia.
- `tests/browser_sleep36.py` comprueba las cuatro especies nuevas con hooks exclusivos de pruebas; smoke V30 y tests Node vigentes. Instalar ZIP incremental sobre V35 y conservar el origen de almacenamiento. Sin backend ni hosting nuevos.

## Actualización V37 — primer ciclo ilustrado de vuelo (2026-12-15)

- `assets/art/chibi/animals/bird/poses/flight.png`: atlas RGBA 2048 × 512, cuatro fotogramas de 512 × 512 con anclaje común del ojo (334,231) y escala uniforme. El registro `BP.art.pose(kind,'fly')` mantiene la ruta; `BP.art.illustratedFlightKinds` identifica el gorrión como primera especie con cuatro poses originales y `version='37'` invalida caché.
- `tools/import_flight_v37.py` reproduce exclusivamente el atlas del gorrión desde `documentacion/referencias/poses-vuelo-v37.png` (Pillow, NumPy, SciPy). El fondo de cuadrícula está incorporado en la imagen original, se elimina y se comprueba que las cajas de los cuatro fotogramas caben en sus celdas. No ejecutar el antiguo `generate_flight.py` encima de poses nuevas aprobadas.
- `src/styles/flight37.css`, cargado después de `motion32.css`, anula la rotación CSS extra del gorrión en vuelo, usa ciclo de .44 s para mascota ambulante, oculta accesorio provisional durante ese estado y respeta movimiento reducido. El fondo mantiene su ciclo existente de .38 s en `cozy27.css` y consume el mismo atlas mediante `nature.js`. El runtime de trayectoria y datos no cambia.
- `tests/browser_flight37.py` comprueba el vuelo tanto en el fondo como en las mascotas mediante hooks exclusivos de pruebas; smoke V30 y tests Node vigentes. Instalar sobre V36 manteniendo origen. Backend y hosting IONOS aplazados; otras cinco especies voladoras y poses terrestres siguen pendientes.

## Actualización V38 — segundo ciclo ilustrado de vuelo (2026-12-15)

- `assets/art/chibi/animals/pigeon/poses/flight.png`: atlas RGBA 2048 × 512 de cuatro celdas, con escala común 0,63 y anclaje del ojo en (310,195). El recorte es asimétrico para conservar la envergadura del segundo fotograma. `BP.art.pose(kind,'fly')` mantiene la ruta; `BP.art.illustratedFlightKinds=['bird','pigeon']` y `version='38'` invalidan caché.
- `tools/import_flight_v38.py` reproduce el atlas desde `documentacion/referencias/poses-vuelo-v38.png` mediante Pillow, NumPy y SciPy. Aísla el componente principal de cada pose y conserva el alfa de los bordes, sin dependencias nuevas en el navegador. El retrato y las otras poses no se reemplazan. No ejecutar generadores antiguos encima de atlas aprobados.
- `src/styles/flight37.css` se conserva como capa común de vuelo ilustrado: selector compartido para gorrión y paloma, sin doble giro, con .44 s para el gorrión y .52 s para la paloma ambulante. `cozy27.css` conserva el ciclo de .38 s para fauna del paisaje; `nature.js` usa el atlas mediante el registro. Accesorios ocultos durante el vuelo de estas dos especies y movimiento reducido respetado. `app.html` actualiza las referencias de caché. Sin cambios en runtime o datos.
- `tests/browser_flight38.py` verifica la paloma en paisaje y mascota ambulante mediante hooks de prueba. Smoke V30 y tests Node ejecutados correctamente. ZIP incremental sobre V37; conservar origen de almacenamiento y copia previa. IONOS, autenticación y backend quedan aplazados.

## Actualización V39 — dos ciclos ilustrados de vuelo (2026-12-15)

- `assets/art/chibi/animals/cockatiel/poses/flight.png` y `assets/art/chibi/animals/lovebird/poses/flight.png`: atlas RGBA 2048 × 512; cuatro celdas. Rutas estables mediante `BP.art.pose(kind,'fly')`. `BP.art.version='39'` invalida caché, `illustratedFlightKinds=['bird','pigeon','cockatiel','lovebird']` documenta los ciclos dibujados.
- `tools/import_flight_v39.py` extrae componentes alfa de las fuentes originales `documentacion/referencias/poses-vuelo-v39-ninfa.png` y `poses-vuelo-v39-agapornis.png`, utilizando Pillow, NumPy y SciPy. Anclaje del ojo en (310,200) / (310,205) y escala 0,65 / 0,87 respectivamente; se verifica que cada pose entra en su celda. La lámina combinada del agapornis conserva también las poses de ninfa no utilizadas. No ejecutar generadores antiguos sobre los atlas aprobados.
- `src/styles/flight37.css` extiende las reglas comunes de vuelo ilustrado a las dos nuevas especies. Periodos ambulantes 0,48 y 0,40 s, sin rotación adicional; se oculta el accesorio anterior solo en vuelo. Movimiento reducido respetado. La fauna del paisaje conserva su ciclo común de .38 s. `src/modules/nature/nature.js` añade ninfa a pradera diurna y agapornis a estanque diurno; conserva las demás combinaciones. `app.html` actualiza referencias de caché. Sin cambios en el runtime de trayectoria ni almacenamiento.
- `tests/browser_flight39.py` valida ambas especies en el paisaje y como mascotas mediante hooks exclusivos de pruebas; smoke V30 y pruebas Node vigentes. ZIP incremental sobre V38. Backend, autenticación e IONOS aplazados; búho y murciélago conservan su aleteo provisional.

## Revisión V40 — 2026-12-15 · Registro y reproducción del vuelo completo

`BP.art.illustratedFlightKinds` en `src/services/art.js` incluye ahora las seis especies voladoras (`bird`, `pigeon`, `cockatiel`, `lovebird`, `owl`, `bat`). `BP.art.pose(kind,'fly')` mantiene la ruta `assets/art/chibi/animals/<kind>/poses/flight.png` con atlas de cuatro celdas de 512 × 512 (2048 × 512 en total). La versión de caché es 40. Los identificadores y la clave de almacenamiento no cambian. `src/modules/nature/nature.js` añade `data-kind` a las capas de vuelo de la fauna para controlar la cadencia mediante CSS; las listas de especies no cambian. `src/styles/flight37.css` desactiva animación corporal duplicada, oculta accesorios durante vuelo y establece 600 ms/ciclo para búho y 380 ms/ciclo para murciélago, tanto en fondo como en mascotas. Sigue respetando movimiento reducido; la trayectoria y orientación las gestiona el motor actual.

Producción reproducible en `tools/import_flight_v40.py` con Pillow, NumPy y SciPy: selección del componente alfa por coordenada del ojo, recorte, anclaje y escala uniforme, sin ampliación. Las fuentes se guardan en `documentacion/referencias/poses-vuelo-v40-buho.png` y `poses-vuelo-v40-murcielago.png`. Prueba específica `tests/browser_flight40.py` verifica las dos especies en bosque nocturno y como mascotas, incluyendo accesorios, cuatro posiciones del atlas, velocidad y movimiento reducido. Pruebas generales de recursos, modelo, almacenamiento y navegador correctas. No se prueba la instalación física. No se ha modificado el backend. La siguiente etapa sustituirá gradualmente los atlas de locomoción y otras poses sin duplicar la lógica ni cambiar los retratos; seguir protocolo de los tres MD y ZIP incremental.

## Revisión V41 — marcha ilustrada del ratón (2026-12-15)

- Registro `BP.art.version='41'`, `BP.art.illustratedWalkKinds=['rat']`; la API `BP.art.pose(kind,'walk')` y las rutas existentes permanecen estables. El atlas `assets/art/chibi/animals/rat/poses/walk.png` es RGBA 2048 × 512, cuatro celdas horizontales. El retrato y demás atlas no cambian.
- `tools/import_walk_v41.py` extrae cuatro poses de `documentacion/referencias/poses-marcha-v41-raton.png` (1254 × 1254 RGB), utilizando `clean` de `tools/import_flight_v37.py` y Pillow, NumPy, SciPy. Aplica escala .74, anclaje horizontal de ojo x=374 y línea de suelo y=478; comprueba que no hay recorte de celdas. No ejecutar generadores antiguos indiscriminadamente sobre los recursos aprobados.
- `src/styles/walk41.css`, cargada después de las capas de movimiento anteriores en `app.html`, establece 600 ms por ciclo y evita balanceo redundante de la mascota ratón. El motor `src/core/runtime.js` sigue controlando trayectoria, orientación, estados y gravedad. La casa reutiliza la misma ruta cuando el actor está en marcha; se ajusta su cadencia. El accesorio de reposo se oculta en marcha hasta disponer de anclaje adecuado y reaparece al volver a reposo. Movimiento reducido respetado por CSS.
- `tests/browser_walk41.py` verifica las cuatro posiciones, sentido de marcha, desplazamiento, reposo, sueño y reducción de movimiento mediante hooks de prueba. Smoke y pruebas Node correctas. Sin cambios en almacenamiento ni backend. Entrega ZIP incremental sobre V40. Próximo: marcha de gato y perro, otras especies, interacciones, casa modular y revisión de frontend. Mantener el protocolo de los tres MD.

## Revisión V42 — marcha del gato (2026-12-15)

- `BP.art.version='42'`; `illustratedWalkKinds=['rat','cat']`. Se mantienen rutas, IDs y almacenamiento. `BP.art.pose('cat','walk')` devuelve el atlas PNG RGBA 2048 × 512 con cuatro celdas. La casa y las mascotas reutilizan el atlas existente por ruta.
- `tools/import_walk_v42.py` usa Pillow, NumPy y SciPy para seleccionar los componentes alfa por el ojo, descartar islas sueltas y alinear las cuatro poses de `documentacion/referencias/poses-marcha-v42-gato.png` a escala .78, ojo x=374 y suelo y=478. No sobrescribe otros atlas.
- `src/styles/walk41.css` añade reglas de gato a 640 ms, evita duplicar balanceo, oculta accesorio de reposo en marcha y conserva movimiento reducido. `app.html` actualiza referencias v42. `tests/browser_walk42.py` verifica el ciclo; pruebas Node y smoke V30 correctas. No se toca el motor de desplazamiento ni el backend. ZIP incremental sobre V41.

## Revisión V43 — marcha del perro (2026-12-15)

- `BP.art.version='43'`; `illustratedWalkKinds=['rat','cat','dog']`. Ruta estable `BP.art.pose('dog','walk')`, atlas RGBA 2048 × 512 con cuatro celdas. La casa y mascotas reutilizan la ruta existente.
- `tools/import_walk_v43.py` usa Pillow, NumPy y SciPy para seleccionar componentes alfa y alinear las cuatro poses de `documentacion/referencias/poses-marcha-v43-perro.png` con escala .75, ojo x=380 y suelo y=478. No sobrescribe otros atlas.
- `src/styles/walk41.css` añade reglas de perro a 680 ms, sin balanceo duplicado y con accesorio oculto durante marcha. Movimiento reducido respetado. `app.html` actualiza referencias v43. `tests/browser_walk43.py` prueba el ciclo; pruebas Node y smoke V30 correctas. Sin cambios en persistencia, motor de trayectoria ni backend. ZIP incremental sobre V42.

## Revisión V44 — salto del conejo (2026-12-15)

- `BP.art.version='44'`; `illustratedWalkKinds=['rat','cat','dog','bunny']`. Ruta estable `BP.art.pose('bunny','walk')`, atlas RGBA 2048 × 512 de cuatro celdas. La casa y mascotas reutilizan la ruta existente.
- `tools/import_walk_v44.py` usa Pillow, NumPy y SciPy para seleccionar componentes alfa y alinear las cuatro poses de `documentacion/referencias/poses-marcha-v44-conejo.png` con escala .78, ojo x=375, suelo y=478 y elevaciones [0,20,54,0]. El arco queda dentro del atlas, sin cambiar la física ni la trayectoria del runtime. No sobrescribe otros atlas.
- `src/styles/walk41.css` añade reglas de conejo a 620 ms, sin balanceo duplicado en mascota y con accesorio oculto durante marcha. Movimiento reducido respetado. `app.html` actualiza referencias v44. `tests/browser_walk44.py` verifica el ciclo; pruebas Node y smoke V30 correctas. Sin cambios en persistencia, motor de trayectoria ni backend. ZIP incremental sobre V43.

## Preparación de V45 — herramientas de marcha (2026-12-15)

- La versión activa de `BP.art` sigue en `44`; no cambia la arquitectura, las rutas de ejecución, los IDs ni `localStorage`.
- `tools/import_walk_atlas.py` es una herramienta de autoría local, no una dependencia de la web. Requiere Pillow, NumPy y SciPy. Recibe una lámina PNG RGBA, cuatro coordenadas de ojo, una escala ≤1, anclaje horizontal, línea de suelo, elevación opcional y cadencia. Crea `walk.png`, `contact.png`, `preview.gif` y `report.json` en una carpeta nueva. No sobrescribe el atlas activo. Ejemplo reproducido sobre la fuente aprobada del conejo: `python tools/import_walk_atlas.py documentacion/referencias/poses-marcha-v44-conejo.png /tmp/bp-preview --eyes 460,308 1090,259 499,811 1095,951 --scale .78 --eye-x 375 --lift 0 20 54 0 --duration-ms 620`.
- `python tests/test_walk_atlas.py` prueba reproducción exacta, límites, transparencia, duración de GIF y protección contra sobrescritura. `python tests/browser_walk_catalog.py` toma la versión y las especies activas de `BP.art`, comprueba sus cadencias y usa el renderizador de habitación real en un contenedor determinista. Añadir cadencias esperadas al integrar futuras especies. Las pruebas históricas se conservan.
- Para terminar V45: revisar una fuente original de cobaya, generar una previsualización, integrar manualmente su `poses/walk.png`, guardar fuente, añadir `guinea` al registro y reglas de marcha con movimiento reducido, actualizar caché y ejecutar pruebas. No promover una hoja provisional ni una infografía. No se añade backend.

## Revisión V45 — marcha de la cobaya (2026-12-15)

- `BP.art.version='45'`, `illustratedWalkKinds=['rat','cat','dog','bunny','guinea']`. `BP.art.pose('guinea','walk')` conserva su ruta. El atlas RGBA 2048 × 512 sustituye únicamente la marcha provisional; retrato y demás recursos siguen intactos. `src/styles/walk41.css` añade cadencia .70 s, elimina balanceo redundante y oculta el accesorio de pie durante la marcha. Actores de habitación y mascotas comparten atlas; movimiento reducido respetado. `app.html` invalida caché.
- Reproducción del atlas desde la raíz (herramienta solo de autoría): `python tools/import_walk_atlas.py documentacion/referencias/poses-marcha-v45-cobaya.png /tmp/bp-guinea-preview --eyes 570,180 1353,180 590,699 1358,698 --scale .65 --eye-x 380 --floor 466 --duration-ms 700`. La fuente original está guardada. No hay ampliación ni cambios en la física.
- `tests/test_walk_atlas.py` añade reproducción exacta y validación de la cobaya; `tests/browser_walk_catalog.py` exige cinco especies y muestrea hasta tres ciclos. Ambos y las pruebas Node/smoke V30 correctos; consultar historial para el detalle de las limitaciones. Se conserva el test histórico V44 sin exigir que valide una versión posterior. No se han cambiado dependencias del frontend, datos, esquema, IDs ni backend. ZIP incremental acumulativo sobre V44, incluye preparación.
- Próxima fase V46: salto de rana, seguido de cangrejo. Mantener el contrato de rutas y atlas.

## V46 — locomoción específica de rana (2026-12-15)

- Se mantiene el contrato de rutas: `assets/art/chibi/animals/frog/poses/walk.png` es un atlas RGBA 2048 × 512 de cuatro dibujos separados. `BP.art.version='46'`, seis especies de locomoción ilustrada (`rat`, `cat`, `dog`, `bunny`, `guinea`, `frog`), 20 de descanso y seis de vuelo. `app.html` actualiza las consultas de caché de `art.js` y `walk41.css`.
- `src/styles/walk41.css` añade cadencia .72 s, elimina balanceo redundante de la mascota rana, oculta accesorio durante salto y respeta movimiento reducido. El actor de habitación usa el mismo atlas; el motor conserva el control de trayectoria y orientación. Elevaciones 0/24/72/0 px en los dibujos, no en la física.
- Reproducción desde la raíz, solo para autoría: `python tools/import_walk_atlas.py documentacion/referencias/poses-marcha-v46-rana.png /tmp/bp-frog-preview --eyes 475,185 1214,128 493,595 1210,704 --scale .82 --eye-x 322 --floor 478 --lift 0 24 72 0 --duration-ms 720`. No ejecutar sobre recursos activos. Fuente original guardada; no se amplía ni se sustituye el retrato.
- Tests de autoría (5 casos) y catálogo (6 especies) actualizados; pruebas Node y smoke V30 correctas. Consultar V46 en el historial para detalle y limitaciones. Sin cambios de almacenamiento, datos, módulos, dependencias ni backend. ZIP incremental de 10 archivos sobre V45 completa.
- Próxima fase V47: cangrejo, desplazamiento lateral específico, seguido de pingüino. Conservar IDs y recursos aprobados.

## V47 — desplazamiento lateral de cangrejo (2026-12-15)

- `BP.art.version='47'`; catálogo de siete locomociones ilustradas: `rat`, `cat`, `dog`, `bunny`, `guinea`, `frog`, `crab`. Se mantiene el contrato de atlas RGBA 2048 × 512 en `assets/art/chibi/animals/crab/poses/walk.png`. Caché de `art.js` y `walk41.css` actualizada en `app.html`.
- `src/styles/walk41.css` añade cadencia .60 s, desactiva balanceo redundante de mascota, oculta accesorio de pie en marcha y respeta movimiento reducido. Actor de habitación usa el mismo recurso; conserva recorrido y espejo horizontal del motor. El personaje se dibuja frontal, no se rota para caminar lateralmente.
- Reproducción de autoría: `python tools/import_walk_atlas.py documentacion/referencias/poses-marcha-v47-cangrejo.png /tmp/bp-crab-preview --eyes 322,241 1074,226 330,744 1071,749 --scale .76 --eye-x 199 --floor 478 --duration-ms 600`. Directorio de salida nuevo, nunca sobre recursos activos. Fuente y retrato conservados.
- Pruebas de autoría (6 casos), catálogo (7 especies), Node y smoke V30 correctas; detalle y límites en historial V47. ZIP incremental sobre V46, 10 archivos. Sin cambios de datos, módulos, dependencias, IDs ni backend.
- Siguiente V48: pingüino, marcha con balanceo. Mantener compatibilidad local y documentación incremental.

## V48 — producción por lotes y pingüino (2026-12-15)

- `BP.art.version='48'`, `illustratedWalkKinds` incluye `penguin` (8 especies). Ruta estable `assets/art/chibi/animals/penguin/poses/walk.png`, RGBA 2048 × 512. CSS .76 s, sin balanceo redundante y con movimiento reducido; el actor de casa comparte atlas y cadencia. `app.html` invalida caché. Sin cambios de arquitectura, dependencias de navegador, datos, rutas existentes ni backend.
- Reproducción individual: `python tools/import_walk_atlas.py documentacion/referencias/poses-marcha-v48-pinguino.png /tmp/bp-penguin-preview --eyes 450,161 1115,162 470,676 1137,676 --scale .94 --eye-x 269 --floor 478 --duration-ms 760`.
- Reproducción agrupada: `python tools/import_walk_batch.py tools/walk_batch_v48.json /tmp/bp-walk-batch`. Manifiesto JSON de entradas con `kind`, `source` (relativa al manifiesto), `eyes`, `scale`, `eye_x`, `floor`, `lift`, `duration_ms`. Por especie se obtiene `walk.png`, `contact.png`, `preview.gif`, `report.json`; `batch-report.json` distingue revisión de rechazo. Rechaza IDs duplicados/desconocidos, fuentes inválidas y carpetas existentes; código de salida 1 si alguna especie falla. No instala automáticamente ni modifica registro/archivos activos. Dependencias solo de autoría: Pillow, NumPy y SciPy, ya utilizadas. `tests/test_walk_batch.py` prueba reproducción exacta de cinco atlas, aislamiento de rechazos y protección contra sobrescritura.
- Pruebas Node, autoría, catálogo de ocho especies y smoke V30 correctas; detalle en historial V48. La galería HTML externa sirve para comparar atlas reales, no es una vista nueva de la app. ZIP incremental de 13 archivos sobre V47; sin eliminaciones. El usuario prefiere varios animales por entrega, pero cocodrilo/salamandra aún no tienen láminas válidas. Mantener compatibilidad local y trabajar en lotes según disponibilidad artística.

## V49 — locomoción del cocodrilo (2026-12-15)

- Registro de arte `BP.art.version='49'`; `illustratedWalkKinds` incluye `rat`, `cat`, `dog`, `bunny`, `guinea`, `frog`, `crab`, `penguin`, `croc` (9/20). Atlas activo `assets/art/chibi/animals/croc/poses/walk.png` RGBA 2048 × 512, cuatro fotogramas independientes. Fuente `documentacion/referencias/poses-marcha-v49-cocodrilo.png`. `walk41.css` incluye cadencia de 800 ms y accesibilidad; `app.html` invalida caché de arte y marcha. Sin cambios en runtime, módulos, datos, IDs, almacenamiento o dependencias frontend.
- `tools/walk_batch_v49.json` amplía el manifiesto anterior con el cocodrilo, reproduce seis atlas; se conserva el manifiesto V48. Se ajustan las pruebas de atlas, lote y catálogo de navegador. ZIP incremental de 12 archivos sobre V48, sin eliminaciones. La galería HTML independiente de nueve atlas es un visor de autoría, no una nueva vista de la app.
- Pruebas Node, autoría, catálogo de nueve especies, smoke y visor independiente correctas (ver historial). Salamandra y oso conservan recursos provisionales porque las nuevas fuentes resultaron ser infografías. Siguiente lote: salamandra, oso, perezoso si se obtienen recursos aptos; luego zorro, pollito y aves. No alterar prioridades de casa, paisaje y jardín ni abordar backend todavía.

## V50 — locomoción de la salamandra (2026-12-15)

- Registro de arte `BP.art.version='50'`; `illustratedWalkKinds` incluye diez especies: `rat`, `cat`, `dog`, `bunny`, `guinea`, `frog`, `crab`, `penguin`, `croc`, `salamander`. Atlas `assets/art/chibi/animals/salamander/poses/walk.png` RGBA 2048 × 512, cuatro fotogramas. Fuente `documentacion/referencias/poses-marcha-v50-salamandra.png`. `walk41.css` añade cadencia de 740 ms, ocultación de accesorio de pie y movimiento reducido; `app.html` invalida caché. Sin cambios en datos, IDs, física, runtime, dependencias ni almacenamiento.
- `tools/walk_batch_v50.json` reproduce siete atlas, conservando el manifiesto anterior. Pruebas de atlas, lote, catálogo y smoke actualizadas o reejecutadas (ver historial). ZIP incremental de 12 archivos, sin eliminaciones. Visor HTML externo con diez atlas embebidos exactamente desde los archivos activos, sin integrarse como módulo de producción.
- Oso y perezoso conservan los recursos provisionales: las nuevas fuentes eran infografías, no ilustraciones aisladas. Proseguir por lotes con oso, perezoso, zorro y pollito y luego aves/murciélago en superficie. Prioridad frontend; no modificar casa, paisajes ni jardín hasta su fase correspondiente. No se ha comprobado en dispositivos físicos ni apertura directa `file://`.

## V51 — locomoción del oso (2026-12-15)

- `BP.art.version='51'`, `illustratedWalkKinds` añade `bear` (11/20). Atlas activo `assets/art/chibi/animals/bear/poses/walk.png` RGBA 2048 × 512, cuatro celdas de 512. CSS .84 s, supresión de oscilación redundante, ocultación temporal de accesorio y movimiento reducido. El actor de habitación comparte el atlas. `app.html` invalida caché de arte y marcha. Sin cambios en runtime, datos, IDs, módulos, dependencias de navegador, almacenamiento o backend.
- Autoría: `python tools/import_walk_atlas.py documentacion/referencias/poses-marcha-v51-oso.png /tmp/bp-bear-preview --eyes 675,165 1580,160 685,603 1583,604 --scale .65 --eye-x 380 --floor 478 --duration-ms 840`. Reproducción agrupada: `python tools/import_walk_batch.py tools/walk_batch_v51.json /tmp/bp-walk-batch-v51`. Se reproducen ocho atlas del manifiesto; ratón, gato y perro mantienen sus importadores originales. El catálogo externo muestra once atlas activos exactos; no añade vistas a la app.
- Node, autoría (10 casos), batch (2 casos), navegador (11 especies) y smoke V30 correctos; ver historial V51 para límites. ZIP incremental 12 archivos sobre V50, sin eliminaciones. Lote incompleto por falta de recursos aislados de perezoso, zorro y pollito; siguen pendientes junto a seis especies voladoras en tierra/percha. Continuar por lotes, sin cambiar el backend ni romper la compatibilidad local.

## V52 — lote de tres locomociones terrestres (2026-12-15)

- `BP.art.version='52'`; `illustratedWalkKinds` contiene las 14 especies no voladoras. Se añaden `sloth`, `fox`, `chick`; atlas activos `assets/art/chibi/animals/{sloth,fox,chick}/poses/walk.png`, RGBA 2048 × 512, cuatro celdas. CSS de marcha: 1.20 s, .64 s y .52 s; conserva lógica de dirección, física, traslado, actores de habitación, movimiento reducido y ocultación provisional de accesorios durante marcha. `app.html` invalida caché. Sin cambios en runtime, datos, almacenamiento, IDs, módulos, dependencias de navegador o backend.
- Autoría reproducible: `python tools/import_walk_batch.py tools/walk_batch_v52.json /tmp/bp-walk-batch-v52` genera once atlas para revisión sin instalarlos; ratón, gato y perro mantienen sus importadores originales. Fuentes aisladas en `documentacion/referencias/poses-marcha-v52-perezoso.png` y `poses-marcha-v52-lote.png`. No se amplían dibujos. Las coordenadas, escalas, base y duración están en el manifiesto. El visor HTML externo contiene los 14 atlas activos exactos y no añade vistas de producción.
- Pruebas y límite de ejecución documentados en V52 de `01_CAMBIOS.md`. `BP_WALK_ONLY=sloth,fox,chick python tests/browser_walk_catalog.py` permite una regresión enfocada; sin filtro recorre todas las especies registradas. ZIP incremental de 15 archivos sobre V51, sin eliminaciones. Próximo lote: gorrión, paloma y ninfa en tierra/percha, seguido de agapornis, búho y murciélago; conservar vuelo. No avanzar a backend hasta autorización.

## V53 — locomoción de aves en suelo (2026-12-15)

- `BP.art.version='53'`; `illustratedWalkKinds` añade `bird`, `pigeon`, `cockatiel` (17/20). Atlas RGBA 2048 × 512 en las rutas existentes de marcha, cuatro celdas, CSS .56/.66/.68 s. `app.html` invalida caché de arte, marcha y runtime. `src/core/runtime.js` introduce `roamPlan9`: solo estas aves voladoras con marcha ilustrada alternan caminar si están en suelo y volar; en el aire pueden seleccionar una trayectoria hacia el suelo. No altera los atlas de vuelo ni la física de arrastre. No es un sistema de perchas ni nuevos dibujos de despegue/aterrizaje. Los actores de habitación mantienen su sistema existente de poses.
- Autoría: `python tools/import_walk_batch.py tools/walk_batch_v53.json /tmp/bp-walk-batch-v53` reproduce 14 atlas, sin instalar. Fuente conjunta aislada en `documentacion/referencias/poses-marcha-v53-aves.png`. No se amplían los dibujos. Pruebas actualizadas, detalle y límites en V53 de `01_CAMBIOS.md`. Catálogo HTML externo de 17 atlas exactos, no vista de producción. ZIP incremental de 15 archivos sobre V52, sin eliminaciones.
- Sin cambios de IDs, almacenamiento, datos, dependencias frontend ni backend. Siguiente lote: agapornis, búho y murciélago; después expresiones y acciones. Mantener compatibilidad local, pendiente de verificar `file://` y dispositivos físicos.

## V54 — catálogo de locomoción completo (2026-12-15)

- `BP.art.version='54'`; `illustratedWalkKinds` contiene las 20 especies. Nuevos atlas RGBA 2048 × 512 para `lovebird`, `owl`, `bat`, cuatro celdas, CSS .62/.80/.76 s. `app.html` invalida caché de arte y marcha. `roamPlan9` de V53 usa el registro y por ello habilita la alternancia suelo/vuelo en los seis voladores sin cambiar el runtime. No se altera la física ni la lógica de almacenamiento.
- Autoría reproducible: `python tools/import_walk_batch.py tools/walk_batch_v54.json /tmp/bp-walk-batch-v54` reproduce 17 atlas sin instalar; ratón, gato y perro mantienen sus importadores originales. Fuente conjunta aislada en `documentacion/referencias/poses-marcha-v54-voladores.png`, sin ampliar. Catálogo HTML externo reconstruido de los veinte atlas exactos. ZIP incremental de 14 archivos sobre V53, sin eliminaciones.
- Pruebas y límites en V54 de `01_CAMBIOS.md`: regresión enfocada de tres especies, plan de seis voladores, smoke general, pruebas de importación; no regresión de navegador completa de las 20 ni dispositivos físicos/`file://`. No hay cambios en IDs, datos, módulos, dependencias frontend ni backend. Próximo paso: parpadeos/expresiones independientes, luego acciones especiales; perchas y transición vuelo/suelo específica siguen pendientes.

### 2026-12-15 · V55 — arquitectura de parpadeos

- `BP.art.version='55'`; `BP.art.blinkKinds` = `rat,bird,cat,dog`. `BP.art.pose(kind,'blink')` resuelve `poses/blink.png` para las especies declaradas, y `idle.png` para las demás. No se alteran los nueve nombres de poses históricos ni sus atlas.
- `animatedCompanion` añade `data-blink`, `--blink` y un desfase visual aleatorio; `expressions55.css` aplica el ciclo únicamente en reposo ambulante. `BP.nature.roomActor` admite el recurso cuando recibe `idle`, sin cambiar las acciones asignadas por habitación. No se añaden timers JS, campos de modelo, dependencias de navegador, migraciones ni cambios en la clave `nuestro-rincon-v3`. Movimiento reducido devuelve el fotograma de ojos abiertos; marcha, vuelo, sueño y otras acciones mantienen su lógica.
- Atlas RGBA 2048 × 512 por especie (abierto, semicerrado, cerrado, abierto), generados desde el retrato existente con retoques locales. Autoría reproducible: `python tools/create_blinks_v55.py <directorio>` (Pillow, NumPy, OpenCV); no instala recursos por sí sola. `tests/test_blink55.py` comprueba igualdad de alfa y de fotogramas abiertos, área modificada y reproducción. `tests/browser_blink55.py` verifica renderizadores y transiciones. Se añade verificación de rutas en `tests/assets.test.cjs`.
- Se ejecutaron las pruebas Node, el test de atlas, el test enfocado Chromium y smoke V30 (25 vistas, 8 habitaciones, 5 resoluciones, persistencia ficticia), correctamente tras corregir especificidad CSS. Sin pruebas físicas, `file://` o regresión completa individual de las 20 locomociones. Se descarta la lámina tipo cartel generada por IA. Parpadeos 4/20; otras expresiones todavía pendientes. Siguiente: más lotes de parpadeos, después expresiones e interacciones. Sin cambios de backend.

### 2026-12-15 · V56 — ampliación de parpadeos

- `BP.art.version='56'`; `blinkKinds` incluye `rat,bird,cat,dog,guinea,bunny,bear,sloth,chick,penguin`. Se añaden seis atlas en las rutas `poses/blink.png` existentes para el registro, con cuatro celdas RGBA de 512 × 512. CSS `expressions55.css` ampliado con cadencias 5,6/6,4/7,0/8,0/5,2/6,8 s; `app.html` invalida caché de registro/CSS. Los renderizadores V55 no requieren cambios. No se modifica la clave de almacenamiento, la física, el modelo ni el backend.
- `tools/create_blinks_v55.py` conserva su nombre y permite reproducir los diez atlas en un directorio de salida sin instalar. `tests/test_blink55.py` los comprueba automáticamente; `tests/browser_blink55.py` ampliado, admite `BP_BLINK_ONLY=guinea,bunny,bear,sloth,chick,penguin` para ejecución enfocada. Pruebas de los diez parpadeos, Node y smoke correctas; detalle en historial V56. ZIP incremental de 15 archivos sobre V55. Sin cambios de dependencias en el navegador.
- El pingüino sustituye al zorro en este lote porque el retrato del zorro tiene ojos cerrados. Se mantiene el fallback `idle` para ese personaje hasta resolver una nueva expresión compatible. No se considera terminado. Parpadeos 10/20; resto de expresiones y acciones pendientes. Sin comprobación física ni `file://`.


### 2026-12-15 · V57 — parpadeos agrupados

- `BP.art.version='57'`; `blinkKinds` incluye 19 especies, todas salvo `fox`. Nuevos atlas RGBA 2048 × 512 en `poses/blink.png` para `frog,croc,salamander,crab,pigeon,cockatiel,lovebird,owl,bat`; `expressions55.css` añade cadencias y `app.html` invalida caché. Los renderizadores V55 no cambian. Fallback de zorro intacto; no se altera física, navegación, modelo ni almacenamiento.
- Autoría reproducible con `tools/create_blinks_v55.py`; `tests/test_blink55.py` comprueba los 19 atlas (límites de área adaptados únicamente para rana y búho), test de recursos Node y pruebas Chromium de parpadeo en dos lotes correctos, incluido vuelo de los seis voladores; smoke general correcto. Véase V57 en historial para alcance, pruebas y límites. ZIP incremental de 19 archivos sobre V56. Sin dependencias nuevas de frontend ni cambios de backend.
- Se adelanta el lote de cinco aves/murciélago para reducir entregas. Próxima V58: pose abierta del zorro y primeras expresiones independientes según calidad; parpadeos 19/20, no equivalen a expresiones emocionales completas. No se probaron dispositivos físicos ni `file://`.

### 2026-12-15 · V58 — navegación y final del catálogo de parpadeos

- `BP.art.version='58'`, `blinkKinds` incluye `fox` (20/20); ruta existente `poses/blink.png`, ciclo 6,3 s. El atlas de zorro tiene abierto/semicerrado/cerrado/abierto; el fotograma cerrado es el retrato original. El autor reproducible `tools/create_blinks_v55.py` usa su propio ojo de marcha y retoque localizado; no altera `portrait/idle.png` ni `poses/idle.png`. Tests de atlas y de navegador actualizados. Se aplazan expresiones independientes de alegría/curiosidad hasta la próxima versión.
- `experience.house()` ya no emite la barra de Widgets/Decorar en Inicio. `settings()` muestra la selección de tarjetas; `saveSettings()` actualiza `m().widgets[own()]` preservando claves no editables. El editor de casa y los accesos existentes se mantienen. `runtime.navPortrait()` genera un PNG estático para grupos, gestor de mascotas, perfiles y marca; el perfil activo actualiza su avatar. El CSS de navegación define dimensiones para desktop y móvil. No se añade almacenamiento, dependencia ni migración; clave `nuestro-rincon-v3` e IDs intactos.
- Pruebas y alcance en el historial V58. El parche incremental se aplica sobre V57, sin eliminaciones. Siguiente: expresiones independientes, comida, juego, interacciones y accesorios; casa y paisajes después. Sin cambio de arquitectura IONOS/backend.

### 2026-12-15 · V59 — reacciones de reposo independientes

- `BP.art.version='59'`; `expressionKinds` = `rat,bird,cat,dog,guinea,bunny`; `pose(kind,'expression')` devuelve el atlas RGBA 2048 × 512, o `idle` si no existe. No sustituye a `blink`, `love`, `special`, `walk`, `sleep` ni `flight`. Las cuatro celdas son neutral, happy, curious, surprised.
- `animatedCompanion` añade `data-expression` y `--expression` solo en especies declaradas; `expressions55.css` selecciona la celda estática por `data-pose`, sin animación repetitiva. `reaction9` y `expireReaction9` usan `pose9`, `until`, `next` y el tick ya existente; limitan la reacción a suelo sin movimiento/arrastre, la caducan aun con menú abierto. El menú dispara sorpresa y al finalizar cariño aparece felicidad; algunas decisiones autónomas permiten curiosidad. No se toca el modelo persistente ni `nuestro-rincon-v3`. Renderizador de habitaciones sin cambios en su planificación.
- Autoría reproducible: `python tools/create_expressions_v59.py <directorio>`; dependencias opcionales Pillow, NumPy y OpenCV solo para autoría. Tests de atlas, navegador enfocado, Node, smoke y navegación V58 correctos (véase historial). ZIP incremental de 17 archivos, sin eliminaciones. Reacciones faciales 6/20, parpadeo/marcha 20/20 y vuelo 6/6. Próximo lote: resto de expresiones, después acciones de comida/juego. Sin cambios de backend.


### 2026-12-15 · V60 — registro de expresiones completo

`BP.art.version='60'`; `expressionKinds` contiene las 20 especies. El registro conserva las rutas y el fallback a idle para valores no registrados. Se añaden 14 atlas `poses/expression.png` (2048 × 512, cuatro celdas). Se mantiene el motor V59 y `expressions55.css` sin cambios: el registro activa las reacciones en el renderizador ambulante con sus temporizadores existentes. Zorro: neutral de `poses/blink.png` celda 0, feliz de `portrait/idle.png`; no se altera ninguna pose previa. `tools/create_expressions_v60.py` reproduce las 14 hojas a partir del arte existente y los helpers de V59 (Pillow, NumPy, OpenCV, solo autoría). Tests de recursos y navegador ampliados a 20 especies. Revisado el shell y conservación de Inicio/nav de V58. No hay migración, dependencia de ejecución ni cambio de clave `nuestro-rincon-v3`. ZIP incremental de 23 archivos sobre V59. Siguiente fase: acciones de alimentación y exploración, antes de juego e interacción; IONOS/backend aplazados. Véase historial para las pruebas y limitaciones.

### 2026-12-15 · V61 — acciones de cuidado en suelo

`BP.art.version='61'`; `careKinds=['rat','bird','cat','dog']`. Se renuevan cuatro `poses/eat.png` y se añaden `poses/drink.png` y `poses/sniff.png` para esas especies; `pose()` devuelve idle si una especie no tiene las nuevas acciones. `animatedCompanion` registra sus variables solo si está declarada. `src/styles/care61.css` controla los ciclos por acción y evita el balanceo general y la superposición incorrecta de accesorios; respeta `prefers-reduced-motion`. El motor `requestCare9`/`beginCare9` usa la planificación y el único tick existentes. Si la mascota está en el aire, encola una acción en memoria y la ejecuta al terminar el descenso. `pose9` cancela la acción pendiente; la cancela también al cambiar de especie o iniciar arrastre. No hay temporizador adicional permanente. `nature.js` y el popup ambulante muestran Beber y Olisquear / explorar únicamente en las cuatro especies registradas. Comer mantiene su acción y contadores previos para todas. Beber/olisquear no alteran contadores, economía ni persistencia. Sin migración, dependencias de navegador, cambios de clave `nuestro-rincon-v3` o backend. Los atlas se reproducen con `python tools/import_care_v61.py documentacion/referencias/acciones_v61_lamina.png <directorio>` (Pillow, NumPy, OpenCV, solo autoría). Pruebas y alcance detallados en el historial V61. ZIP incremental de 25 archivos. Próximos lotes de acciones y después juego/interacciones; se mantiene IONOS aplazado.

### 2026-12-15 · V62 — extensión de acciones sin modificar el motor

`BP.art.version='62'`; `careKinds=['rat','bird','cat','dog','guinea','bunny','bear']`. Tres atlas nuevos/reemplazados por cada nueva especie (eat/drink/sniff), RGBA 2048 × 512. La declaración activa automáticamente el menú ambulante y el diálogo de Mascotas virtuales ya existentes; la cocina hereda eat con cadencia de 640 ms. `care61.css` amplía su selector de cocina, sin cambiar lógica de temporización, premios, datos, almacenamiento ni permisos. Las 13 especies no registradas mantienen comida provisional, y no muestran beber/explorar hasta tener arte propio. Reproducción: `python tools/import_care_v62.py documentacion/referencias/acciones_v62_lamina.png <directorio>` (Pillow, NumPy, OpenCV, solo autoría). Tests V61/V62 de recursos, smoke, navegación y navegador enfocado; detalle de un fallo intermitente de regresión y su repetición satisfactoria en historial. ZIP incremental de 20 archivos, sin eliminaciones. Próximo: perezoso, zorro y pollito más otros recursos válidos; IONOS/backend aplazados.


### 2026-12-15 · V63 — tercer lote de acciones

`BP.art.version='63'`; `careKinds` añade `sloth`, `fox`, `chick` (10 especies). Nueve atlas eat/drink/sniff RGBA 2048 × 512; menú de V61 y cadencia de cocina 640 ms reutilizados. Fallback para diez especies restantes. Sin cambios en runtime, modelo, almacenamiento `nuestro-rincon-v3`, economía ni backend. Reproducción: `python tools/import_care_v63.py documentacion/referencias/acciones_v63_lamina.png <directorio>` (Pillow, NumPy, OpenCV, solo autoría). Pruebas de recursos, navegador, smoke y navegación descritas en historial V63, incluido ajuste del muestreo de aterrizaje. ZIP incremental de 20 archivos. Siguiente: rana, cocodrilo, salamandra, cangrejo, pingüino y después aves restantes. IONOS aplazado.


### 2026-12-15 · V64 — cuarto lote de cuidado

`BP.art.version='64'`; `careKinds` añade `frog`, `croc`, `salamander` (13 especies, 39/60 acciones). Nueve atlas eat/drink/sniff RGBA 2048 × 512, menús y motor V61 reutilizados, cocina 640 ms. Fallback para siete especies restantes, sin cambios de runtime, modelo, almacenamiento `nuestro-rincon-v3`, economía ni backend. Reproducción: `python tools/import_care_v64.py documentacion/referencias/acciones_v64_lamina.png <directorio>` (Pillow, NumPy, OpenCV, solo autoría). Pruebas de recursos, navegador, smoke y navegación descritas en historial V64; se registra timeout intermitente de aterrizaje antes de beber, repetición correcta sin cambios. ZIP incremental de 20 archivos, sin eliminaciones. Siguiente: cangrejo y pingüino y después cinco especies voladoras restantes. IONOS aplazado.
