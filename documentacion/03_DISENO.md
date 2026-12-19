# Bigotes & Plumas — sistema de diseño y dirección artística

**Revisado:** 15 de diciembre de 2026 · V61. Documento vivo: actualizarlo cada vez que cambie una decisión de diseño. Consultar `01_CAMBIOS.md` y `02_PROYECTO.md` antes de editar.

## Referencia aprobada

![Concepto de casa cozy aprobado](referencias/casa_cozy_aprobada.png)

Esta es una **referencia conceptual**, no una captura del producto ni un fondo que se deba incrustar entero. El usuario aprobó la casa iluminada con habitaciones diferenciadas, vegetación, objetos detallados, animales haciendo acciones y paisaje acogedor. La dirección final se acerca a un videojuego cozy ilustrado (pixel art fino en el entorno y Chibi HD pintado en los animales). No a un panel corporativo decorado ni una imagen estática que simula botones.

### Principios

- Identidad cálida, natural, artesanal: color salvia/musgo de día, lavanda/ciruela de noche, madera, crema, iluminación dorada y flores. Diseño tipo Unslop: jerarquía clara, contraste suficiente, espacios compactos, controles consistentes, pocos adornos que compitan con el contenido.
- Español directo, sin frases motivacionales no solicitadas ni exceso de diminutivos. Mantener Bigotes & Plumas como marca; nombre de casa y personas configurables. Iconos gráficos propios en lugar de emojis genéricos; el usuario quiere poder dibujar y reemplazar todos sus iconos.
- Casa como centro de navegación + menú tradicional; personalización en editor separado por habitación. Objetos reconocibles y clicables con etiquetas discretas. Un animal visible por habitación, seleccionado aleatoriamente; las mascotas del editor también deben existir, no solo el fondo.
- Diseño adaptable a móvil/tablet/escritorio; fondos cubren viewport sin estirar, recortar de forma razonable o usar versión vertical; casa 4×2 en escritorio y 2×4 en móvil; controles cómodos, sin desbordamientos, movimiento desactivable y `prefers-reduced-motion`.
- Datos y lógica independientes de los recursos: futuros paquetes Woodland, Witchy, Sakura, Space, Underwater, etc. no son apps distintas. Mantener IDs de especie, objeto, habitación y módulo.

## Animales: decisión artística

Se eligió originalmente estilo **B / Chibi Pixel**, con proporciones redondeadas, expresiones suaves y especies reconocibles. Tras varias pruebas, se rechazaron SVG, bordes negros, ampliación de sprites, desenfoque y trazados automáticos con formas extrañas. El **gorrión V26**, con plumaje marrón/crema, anatomía de gorrión y textura pintada, es el patrón de calidad aprobado. El agapornis, cobaya y pollito V26 son la misma familia de ilustración; revisar junto con los demás. No sustituir ese estilo por figuras vectoriales genéricas o animales de otra estética.

**Formato final:** PNG con alpha transparente, master ideal 1024×1024 o más por pose, export de 512×512 (y 256 para iconos si conviene), contorno marrón/verde/malva coloreado en lugar de negro, líneas suaves, legibilidad tanto a 48 px como a 200 px, sin halo blanco, sin fondo ni sombras externas recortadas. Guardar originales separados del export. Cada especie conserva la silueta y colores aprobados; redibujar detalles anatómicos y texturas de pelaje/plumas sin convertirla en animal realista ni perder expresión Chibi. No considerar la resolución nominal como prueba de nitidez.

### Catálogo de 20 especies

| ID | Especie | Rasgo que debe conservar / comprobar |
|---|---|---|
| rat | Ratón | Orejas rosas grandes, cola larga y bigotes; hocico fino. |
| bird | Gorrión | Capucha parda/gris, garganta oscura, pico cónico, plumaje en capas. Referencia V26. |
| pigeon | Paloma | Cuerpo compacto, cabeza gris, cuello lavanda/verde iridiscente, alas barradas. |
| cat | Gato | Tricolor, orejas triangulares, cola y pose tumbada. |
| dog | Perro | Dorado, orejas caídas, nariz visible, cola expresiva. |
| cockatiel | Ninfa | Cresta amarilla, mejilla naranja, gris y blanco, cola larga. |
| lovebird | Agapornis | Cara melocotón, verde, pico curvo, cola corta azulada. |
| guinea | Cobaya | Tricolor, cuerpo redondo y bajo, orejas plegadas, sin cola visible. |
| bear | Oso | Marrón, orejas redondas y hocico claro. |
| sloth | Perezoso | Brazos largos, máscara facial, expresión tranquila. |
| owl | Búho | Ojos grandes, plumaje marrón/crema, disco facial y alas. |
| penguin | Pingüino | Pecho crema, dorso gris oscuro, pico y pies amarillos. |
| croc | Cocodrilo | Hocico alargado, escamas suaves, cola. |
| frog | Rana | Verde, ojos altos, vientre claro, patas para saltar. |
| salamander | Salamandra | Cuerpo oscuro con manchas doradas y cola, no lagarto genérico. |
| crab | Cangrejo | Pinzas y patas diferenciadas, color coral. |
| bat | Murciélago | Membranas malva, dos alas articuladas, orejas y cara expresiva. |
| bunny | Conejo | Blanco/crema, orejas largas, nariz rosada y cola pequeña. |
| fox | Zorro | Naranja, pecho crema, hocico agudo y cola voluminosa. |
| chick | Pollito | Plumón amarillo, pico pequeño, patas reconocibles; conservar mejora V26. |

**Estado V28 (arte conservado de V27):** catálogo visual todavía mixto. Cuatro nuevos de V26; 16 necesitan redibujo a nivel del gorrión. V27 añade vuelo articulado de gorrión, agapornis y murciélago y reutiliza otras tres hojas de vuelo. No se han realizado 20 masters nuevos. El redibujo de especies y poses es la fase siguiente, no otro filtro de ampliación.

### Movimiento

- Poses mínimas: idle/parpadeo, walk (patas alternan), run, drag, sleep (respiración), eat, play, love, special, fly solo para voladores. Mantener 4 o más frames coherentes; futuro 6–8 para transiciones. No usar escalado de todo el animal como sustituto de una acción.
- Voladores: gorrión, paloma, ninfa, agapornis, búho y murciélago. Fases ala arriba/medio/abajo/medio, cuerpo y cabeza estables; aleteo 0,36–0,42 s por ciclo, vuelo y desplazamiento independientes. La V27 articula recortes del arte actual como solución intermedia.
- Dormir por la noche, arrastre táctil/ratón, gravedad para terrestres, vuelan al soltar, vuelven a pasear, visitantes aleatorios, interacciones sociales. Personalidad cambia automáticamente, no manual. No penalizar ausencia; ninguna mascota/planta muere por no usar la app. Cada especie con una acción propia (perro cola, gato tumbarse, rana salto, etc.).
- Accesorios: aplazar redibujo hasta aprobar cada animal. Cada especie tendrá sus propios PNG y anclaje por pose y tamaño, nada de colocar un sombrero universal encima de una cresta o ala. Vestidor con previsualización, selección visible y sin radio encima del arte.

## Paisaje, casa y jardín

Paquete Chibi actual: bosque, playa, fondo marino, pradera, montaña, estanque, cada uno día/noche. V27 usa 1920×1080 horizontal y 1000×1600 vertical para fondos; jardín 1920×1080. Los PNG se colocan como fondo, la flora/fauna animada como capas independientes y la UI encima. El fondo no debe contener texto, tarjetas, animales permanentes, sombras del menú, muebles clicables ni logotipos. Referencia final: montañas, vegetación detallada, luces cálidas, pincelada/píxel fino, movimiento de hojas/olas, nubes y fauna adecuada al entorno. Las variantes V27 son una primera pasada procedural, no la ilustración final. Se pueden sustituir en las mismas rutas sin reprogramar.

Casa: techo independiente; pared, suelo, marcos, decoración y objetos como capas. Ocho habitaciones con función visible: salón (sofá/TV); cocina (nevera/fogones/mesa); despacho (ordenador/pizarra/calendario); dormitorio (cama/buzón/diario); jardín (patio real con valla, macetas y camino); biblioteca (libros); desván (baúl/mapa); hucha (hucha cerámica y ahorro). El editor permite visitar habitaciones por separado y mover objetos, comprar/desbloquear paredes/suelos/muebles con limones. No sustituir una habitación por una imagen de todos sus muebles que impida recolocarlos. Los objetos y texturas deben ser recursos separados. Hucha de cerámica rosada con hocico unido a cabeza y perspectiva coherente (V26), no caricatura de cerdo plana.

Jardín: plantas por slot, etapas semilla/brote/joven/floración, riego y abono opcional, tiempo real; plantas y árboles de estudio se reflejan en bosque compartido. Patio exterior con tierra/césped, valla, camino, flora y una zona para macetas interactivas. No cambiar posiciones de planta/slots sin migración. La V27 incorpora un fondo nuevo sin elementos interactivos horneados; la UI de plantas permanece en HTML.

Moneda: **limón cute sin cara**, contorno cálido, hoja natural, contraste legible pequeño. No emoji genérico en el resultado final. Cuatro candidatos V26 sin cara; decisión final pendiente del usuario. No mostrar saldo en el inicio; tienda separada.

## Briefs para continuar la producción de imágenes en otro chat

### Lote A — animales

> Crea una lámina de sprites PNG de ilustración Chibi HD con textura pintada y contornos suaves coloreados, siguiendo el gorrión V26 aprobado (adjuntar `assets/art/chibi/animals/bird/portrait/idle.png`). **No generar una web, interfaz, dashboard, capturas, tarjetas, texto ni habitaciones.** Cuadrícula de 4×4 celdas iguales, sujetos completos, separación amplia, mismo tamaño visual, fondo transparente o blanco puro para recorte, sin sombras externas. En orden: ratón, paloma, gato, perro; ninfa, oso, perezoso, búho; pingüino, cocodrilo, rana, salamandra; cangrejo, murciélago, conejo, zorro. Anatomía según la tabla, coherencia de estilo. Preferir lotes de 4 especies o imágenes individuales de 1024² para preservar detalle. Revisar cada animal al 100 %, al 48 px y sobre fondo claro/oscuro antes de sustituirlo. Después producir poses en hojas de igual tamaño, no ampliar sprites de baja resolución.

### Lote B — fondo y objetos

> Crear exclusivamente ilustraciones PNG independientes, no una captura de app. Usar `referencias/casa_cozy_aprobada.png` solo como dirección artística. Un paisaje por imagen, de día y de noche: bosque, playa, fondo marino, pradera, montaña, estanque; horizontal 16:9 y vertical móvil, composición con espacio central tranquilo, detalle en bordes y primer plano. Después crear jardín de una casa con sendero, valla, flores, árboles, caseta y zonas libres para macetas. Finalmente, crear objetos aislados (sofá, televisión, cocina, nevera, escritorio, cama, estantería, baúl, hucha, luces, ventana, cuadros, plantas y decoración) PNG transparente, vista frontal/3⁄4 consistente, texturas suaves, bordes cálidos. Separar techo, pared/suelo y vegetación. No incluir etiquetas ni controles en las imágenes.

### Lote C — accesorios y nuevos paquetes

> Una vez aprobados retratos y poses, generar accesorios específicos por especie y pose en PNG transparente, ajustados a su anatomía: lazo ratón, bufanda gorrión, boina paloma, collar perro, accesorios de ninfa compatibles con cresta, etc. Anclajes definidos en registro de arte, no pegar un sombrero universal. Luego crear otros paquetes visuales sin modificar funcionalidad.

## Nota de revisión V28 — 2026-12-14

No se ha cambiado la estética aprobada ni se han generado nuevos retratos. Se han movido todos los recursos activos a `assets/art/chibi/` y se han centralizado sus rutas en `BP.art`. La nueva jerarquía permite entregar exclusivamente los PNG de cada especie, accesorio, objeto o fondo sin reescribir los módulos. La referencia de casa sigue siendo un concepto, no una captura ni una imagen de fondo de la app. Las hojas de vuelo V27 siguen siendo una solución intermedia articulada. Los accesorios comunes permanecen provisionales; el siguiente lote artístico debe consistir en retratos originales en PNG, no interpolaciones ni SVG.

## Prioridades posteriores

1. V28: migración de arte y CSS terminada sobre el ZIP real. Continuar con el catálogo HD, sin modificar rutas ni funcionalidad.
2. Aprobar catálogo HD de 20 animales; poses; después accesorios.
3. Arte final de fondos, habitaciones, objetos, jardín y flora/fauna animada; probar responsive, rendimiento y modo reducido.
4. Supabase con hogares y permisos. Después juegos reutilizables con cualquier mascota, sonidos ambientales propios/licenciados y reproductor opcional.

## Revisión V29 — primer lote artístico y base común

![Lote A: ratón, paloma, perro y ninfa](referencias/animales-lote-a-v29.png)

Los cuatro nuevos retratos tienen siluetas redondeadas, textura de pelo/plumaje pintado, contorno de color y transparencia. Ratón taupe con grandes orejas rosa, paloma gris lavanda con reflejos verdes y violetas, cachorro dorado de orejas caídas, ninfa amarilla y gris con mejilla naranja y cresta reconocible. El gorrión V26 sigue siendo la referencia de calidad y no se modifica. Los cuatro retratos V26 + cuatro V29 forman ocho especies en la línea ilustrada; quedan doce antiguas. Lote A pendiente de validación visual del usuario. El retrato se dibuja a resolución original y se reduce al lienzo de 512; no SVG ni interpolación del pixel original. Las hojas de poses del lote usan movimientos intermedios y ala articulada para dos aves. Pendiente producir sueño con ojos cerrados, poses completas de vuelo, locomoción y acciones individuales. Accesorios se conservaron y se revisarán tras aprobar poses.

Interfaz: `frontend29.css`. Día: crema cálida #fffaf0, salvia #66876e, texto #35463a. Noche: ciruela #30283b, lavanda #b9a1d6, texto crema #f7ecdf. Tipografía de títulos serif local y texto system-ui. Controles coherentes, etiquetas más legibles, borde suave, tarjetas compactas y fondo visible. La casa permanece como composición modular, el arte de muebles/fondos sigue siendo V28 y no es la referencia final. Mantener paisajes de cobertura total, dos columnas de habitaciones en móvil, accesos funcionales y widgets configurables.

## Revisión V30 — lote B de animales

![Lote B: gato, oso, perezoso y búho](referencias/animales-lote-b-v30.png)

- Gato tricolor de pelo suave, cola curvada y orejas triangulares; oso marrón de hocico crema, orejas redondas y almohadillas; perezoso de máscara facial y garras visibles; búho pardo con discos faciales claros, ojos ámbar y plumas superpuestas. Nueva ilustración original con contornos cálidos coloreados y textura pintada, sin vectorización.
- Se mantiene el estilo del gorrión V26 y los ocho animales ya renovados. No se sustituye ningún otro dibujo. Doce de veinte especies tienen ahora la dirección HD; el lote B queda pendiente de aprobación visual del usuario.
- Las exportaciones actuales son retratos de 512 × 512 con espacio transparente y hojas de cuatro frames. El original conjunto se conserva a 1254 × 1254; no se declara que cada pose sea un dibujo de 1024 px. Las animaciones son provisionales (transformación de retratos, ala recortada para búho), no poses dibujadas individualmente.
- Siguiente lote: pingüino gris/crema, cocodrilo verde de hocico alargado, rana verde de ojos altos y salamandra oscura de manchas doradas. Después cangrejo coral, murciélago malva, conejo crema y zorro naranja. Mantener el brief de láminas aisladas, no usar imágenes de una interfaz para los sprites.
- Poses reales de sueño, locomoción y vuelo, accesorios adaptados a cada animal, casa, fondos y jardín final continúan pendientes. El sistema visual de interfaz V29 sigue activo.

## Revisión V31 — 2026-12-14 — catálogo de veinte especies, primera pasada

![Lote C: pingüino, cocodrilo, rana y salamandra](referencias/animales-lote-c-v31.png)

![Fuente del lote D: cangrejo, murciélago, conejo y zorro (segunda fila)](referencias/animales-lote-d-v31.png)

Los veinte personajes tienen ya una primera ilustración renovada con el acabado pintado inspirado en el gorrión. Se mantienen los doce anteriores. Pingüino con tonos gris lavanda y crema, cocodrilo verde de hocico alargado y cola, rana de ojos altos y manchas verdes, salamandra oscura con manchas amarillas, cangrejo coral de dos pinzas, murciélago malva con membranas abiertas, conejo crema de orejas rosadas y zorro naranja de cola esponjosa. Sin SVG, sin bordes negros añadidos, sin fondo permanente. Los cuatro últimos son recortes de catálogo de resolución de origen menor, no ilustraciones individuales HD nativas; podrán sustituirse por masters mayores. Mantener sus identidades y proporciones en las siguientes fases. No utilizar maquetas generadas de interfaz como recursos de personaje.

Movimiento: 288 fotogramas intermedios nuevos, derivados de los ocho retratos; la animación del murciélago articula las dos alas, con el cuerpo estable. Quedan pendientes las poses originales de sueño, marcha, comida, juego y vuelo; no confundir transformaciones de una ilustración con poses dibujadas. El catálogo está completo como primera pasada visual, no como producción final de animación ni aprobación definitiva de cada dibujo. Accesorios sin cambios hasta definir poses y anclajes. Mantener la referencia artística de casa, con PNG independientes de paredes, suelo, muebles y vegetación.


## Revisión V32 — 2026-12-14 — primer lote de poses de sueño

![Posturas originales de descanso](referencias/poses-descanso-v32.png)

Se conserva la identidad de los veinte retratos, y se añaden cuatro nuevas ilustraciones originales: ratón con cola alrededor del cuerpo, gorrión recogido con ojos cerrados, gato tricolor enroscado y cachorro dorado acostado con las patas recogidas. Contornos coloreados, textura pintada y PNG transparente; las poses son independientes del retrato y no un retrato aplastado. La lámina de origen contiene cuatro dibujos, de aproximadamente 518–573 px de anchura útil; las exportaciones se reducen y centran al mismo lienzo que los retratos. Cada pose incluye cuatro fotogramas de respiración derivados del dibujo; aún no son cuatro posturas pintadas separadas.

La acción «Tumbarse» del gato utiliza la nueva postura baja. No debe caminar mientras duerme; en las habitaciones se detiene el desplazamiento del actor dormido. Se evita animación corporal doble, se mantiene el punto de contacto inferior y los accesorios se ocultan temporalmente al tumbarse si no tienen anclaje específico. Sofá y dormitorio priorizan aleatoriamente las especies renovadas hasta completar las otras dieciséis. Los ojos permanecen cerrados durante el ciclo. Mantener el estilo Chibi pintado, sin borde negro ni SVG; usar fuentes grandes y poses separadas para acciones futuras. El intento de generar vuelo original produjo una maqueta y no se utiliza. No se modifican los seis atlas de vuelo existentes en esta revisión.

Dirección general sin cambios: casa aprobada modular, paisajes ilustrados, jardín vivo, accesorios específicos posteriores; sistema visual V29 vigente. Pendientes: resto de sueño, vuelo dibujado, caminar, cola del perro, comer, jugar y otras acciones propias. No presentar el catálogo completo de poses como terminado.


## Revisión V33 — 2026-12-14 — segundo lote de sueño

![Segundo lote de descanso: paloma, ninfa, agapornis, cobaya](referencias/poses-descanso-v33.png)

Cuatro nuevas ilustraciones originales en la misma técnica pintada: paloma gris-lavanda con cuello irisado, ninfa de cresta amarilla y mejilla naranja, agapornis de cara melocotón y alas verdes, cobaya tricolor recogida. Ojos cerrados y cuerpo descansando de forma natural; no son los retratos de pie deformados. Se conservan las ilustraciones de vigilia. La lámina de origen mide 1254 × 1254; los dibujos útiles tienen entre 538 y 595 px de ancho. Cada pose se normaliza al lienzo transparente de 512 × 512 con contacto inferior y cuatro frames derivados de una respiración sutil. No son cuatro poses pintadas independientes. Se mantiene la escala de la familia Chibi HD, el contorno coloreado y la ausencia de SVG.

Ocho especies de veinte disponen de postura de descanso propia. En el salón y dormitorio se elige aleatoriamente entre ellas, sin repetir especie. Al dormir en pantalla no hay doble deformación, las mascotas permanecen quietas y se ocultan los accesorios sin anclaje de sueño. Respeto de `prefers-reduced-motion` comprobado. Las dos láminas adicionales no válidas fueron descartadas; oso, perezoso, conejo, zorro y las otras ocho especies pendientes mantienen su animación anterior. No usar maquetas de la interfaz como recurso gráfico final.

El resto de decisiones visuales de V32 no cambia. Próxima producción: completar los doce descansos pendientes; después ciclos de locomoción y vuelo, interacciones, muebles, habitaciones, paisajes, jardín y accesorios específicos. Mantener la referencia artística de casa ya aprobada.

## Revisión V34 — tercer lote de descanso

![Oso, perezoso, conejo y zorro dormidos](referencias/poses-descanso-v34.png)

Oso marrón acurrucado sobre sus patas; perezoso con máscara facial, brazos recogidos y garras claras; conejo crema tumbado con orejas largas relajadas y ojos cerrados; zorro rojizo enroscado sobre su cola de punta crema. Mantener el estilo de acuarela Chibi, contornos cálidos, detalle de pelo y retratos V31 intactos. La fuente original muestra cuadrícula incorporada; las hojas exportadas son PNG transparentes de verdad. Revisadas sobre fondo oscuro. La respiración se simula con cuatro variaciones sutiles de una postura original, no con poses dibujadas por separado. Accesorios de sueño aún sin anclajes propios, se ocultan durante el descanso.

Estado: 12/20 posturas de sueño originales. Siguiente lote: búho, pingüino, cocodrilo, rana; después salamandra, cangrejo, murciélago y pollito. Mantener los rasgos aprobados de cada especie. Continúan pendientes las secuencias dibujadas de locomoción, vuelo, comida y juego; casa, paisajes y jardín según referencia aprobada. No sustituir el diseño de toda la aplicación por una maqueta estática.

## Revisión V35 — cuarto lote de descanso (2026-12-15)

![Búho, pingüino, cocodrilo y rana dormidos](referencias/poses-descanso-v35.png)

Búho marrón y crema con alas recogidas y penachos; pingüino gris violáceo, vientre crema, pico y patas naranja, cabeza baja; cocodrilo verde de hocico alargado y cola enroscada, escamas visibles y ojos cerrados; rana verde moteada con extremidades recogidas. Se conserva el estilo Chibi de acuarela, contornos cálidos no negros, textura pintada y ausencia de SVG. Los retratos previos siguen intactos. Fuente de 1254 × 1254 con transparencia real y dibujos aislados de 524–667 px de anchura útil. Se han revisado los recortes sobre el fondo oscuro.

Cada pose tiene cuatro variaciones sutiles de respiración con anclaje inferior fijo, no cuatro dibujos independientes. La casa incorpora automáticamente estas especies al sorteo de animales en el sofá y la cama; se respetan el movimiento reducido y los accesorios ocultos durante el sueño. 16/20 posturas de sueño originales: faltan salamandra, cangrejo, murciélago y pollito. Continúan pendientes las poses originales de vuelo, locomoción y otras acciones, la casa modular y sus muebles, paisajes, jardín y accesorios por especie. Mantener la referencia artística aprobada y no utilizar maquetas estáticas de interfaz como aplicación funcional.

## Revisión V36 — último lote de descanso (2026-12-15)

![Salamandra, cangrejo, murciélago y pollito dormidos](referencias/poses-descanso-v36.png)

Salamandra marrón con manchas amarillas y cola recogida, cangrejo coral con pinzas cerradas hacia el cuerpo, murciélago malva envuelto en sus alas, pollito dorado con la cabeza baja. Ojos cerrados, contornos cálidos, detalle pintado de acuarela y transparencia real; mantener la identidad de los retratos V31. Fuente de 1254 × 1254, anchuras útiles de 554–597 px. No SVG. Se genera un ciclo sutil de respiración desde una única pose dibujada por animal, con cuatro variaciones y contacto inferior fijo. El murciélago descansa envuelto en sus alas, sin añadir aún una animación de suspensión boca abajo. Revisadas las siluetas sobre fondo oscuro.

20/20 especies con postura de sueño ilustrada. Las demás acciones no están terminadas: prioridad siguiente a poses dibujadas de vuelo y locomoción, después interacciones, muebles, habitaciones, fondos, jardín y accesorios ajustados por especie. No cambiar el estilo de los retratos aprobados ni sustituir la interfaz funcional por una maqueta. Los accesorios actuales se ocultan durante el sueño hasta tener anclajes específicos. Mantener el movimiento reducido.

## Revisión V37 — primer ciclo de vuelo dibujado (2026-12-15)

![Cuatro poses originales de vuelo del gorrión](referencias/poses-vuelo-v37.png)

El gorrión de plumaje cálido castaño/crema, garganta oscura y pico marrón mantiene el retrato V26 como referencia. Cuatro nuevos dibujos de cuerpo completo: alas arriba, alas extendidas, alas abajo y recogida parcial. Se mantienen los detalles de plumas pintadas, contornos cálidos no negros y estética Chibi. La lámina RGB de 1254 × 1254 tiene cuadrícula incorporada; los atlas finales tienen transparencia real. Se alinea el ojo y se mantiene la misma escala de las cuatro poses para evitar saltos de tamaño. No son cuatro deformaciones del retrato y no se usa SVG. Se revisó el resultado sobre fondo oscuro; pequeñas diferencias de dibujo entre fotogramas son propias de esta primera pasada.

La trayectoria se controla por separado del aleteo, se evita una segunda rotación CSS y se conserva la orientación de vuelo. El accesorio anterior no se superpone durante el vuelo del gorrión hasta disponer de su anclaje por pose. El fondo y las mascotas usan las cuatro poses, respetando movimiento reducido. El cartel generado al intentar la paloma se descarta como fuente de sprites; cinco especies restantes aún utilizan el aleteo provisional. Progreso: descanso 20/20, vuelo original 1/6. Despegue/aterrizaje dibujados, locomoción y demás acciones pendientes, igual que casa, muebles, paisajes, jardín y accesorios. No usar maquetas de la interfaz como recurso final.

## Revisión V38 — vuelo ilustrado de la paloma (2026-12-15)

![Cuatro poses de aleteo de la paloma](referencias/poses-vuelo-v38.png)

Mantener el retrato de paloma V29: cuerpo gris lavanda, cuello irisado verde y malva, ojo ámbar y pico claro. Cuatro nuevos dibujos de cuerpo completo, en la secuencia alas arriba, extensión, alas abajo y recogida parcial. Misma dirección hacia la derecha y escala común; el ojo se ancla en las cuatro celdas para reducir el salto de posición. PNG transparente, acuarela con plumas superpuestas, contornos de color y sin SVG. La fuente de 1254 × 1254 tiene alfa real y los recortes útiles abarcan entre 498 y 665 píxeles de anchura. Se ha revisado la lámina sobre fondo oscuro; quedan pequeñas variaciones de anatomía entre poses dibujadas.

La trayectoria sigue separada del aleteo. El gorrión conserva su ciclo y la paloma ambulante usa una cadencia algo más lenta. Los accesorios anteriores se ocultan durante vuelo hasta tener anclajes propios. Descanso 20/20 y vuelo original 2/6; la ninfa conserva su aleteo provisional, porque la lámina generada no era una fuente independiente de alta resolución. Pendientes ninfa, agapornis, búho, murciélago, despegue/aterrizaje ilustrados, locomoción, otras interacciones, casa modular, muebles, paisajes, jardín y accesorios. Conservar movimiento reducido, retratos aprobados y la referencia de casa; no confundir maquetas con capturas funcionales.

## Revisión V39 — vuelo de ninfa y agapornis (2026-12-15)

![Ninfa en cuatro poses de vuelo](referencias/poses-vuelo-v39-ninfa.png)

![Lámina combinada con las poses de vuelo del agapornis](referencias/poses-vuelo-v39-agapornis.png)

Ninfa de cresta amarilla, mejilla naranja, alas gris lavanda y crema, cola larga; agapornis de cara melocotón, cuerpo verde, remiges azuladas y pico claro. Se mantienen los retratos aprobados y los contornos de color, acuarela y textura de plumas. Cuatro nuevos dibujos de cuerpo completo por especie, mirando a la derecha: alas arriba, extensión, alas abajo y retorno parcial. Alineación anatómica del ojo y escala común por especie, sin deformar la ilustración original. PNG transparente; las poses del agapornis proceden de una lámina combinada y tienen menor resolución nativa que las de ninfa, aunque las celdas se exportan a 512 × 512 sin ampliar los dibujos. Pueden apreciarse pequeñas variaciones pictóricas entre fotogramas. Revisión sobre fondo oscuro.

La trayectoria sigue independiente de la animación de alas. Los accesorios anteriores se ocultan durante vuelo hasta tener anclajes propios. En pradera y estanque diurnos se incorporan las nuevas especies como fauna; los paisajes nocturnos no cambian. Descanso 20/20 y vuelo original 4/6. Pendientes búho y murciélago, despegue/aterrizaje dibujados, locomoción, otras interacciones, casa modular, muebles, paisajes, jardín y accesorios. Mantener la referencia artística aprobada, movimiento reducido, retratos y las funcionalidades interactivas; no confundir maquetas con capturas funcionales.

## Revisión V40 — vuelo de búho y murciélago (2026-12-15)

![Búho en cuatro poses de vuelo](referencias/poses-vuelo-v40-buho.png)

![Lámina combinada de la que se extraen las cuatro poses del murciélago](referencias/poses-vuelo-v40-murcielago.png)

Búho marrón cálido de ojos ámbar y plumas superpuestas; murciélago malva con orejas grandes rosadas, pelaje suave y membranas con nervaduras. Cuatro ilustraciones distintas por especie, mirando a la derecha, con alas arriba, extensión, descenso y retorno. Se preservan las texturas de acuarela, los contornos de color y los retratos aprobados; sin SVG. Las imágenes se alinean en el ojo a escala constante dentro de celdas transparentes de 512 × 512. No se amplían los dibujos. La lámina combinada del murciélago tiene menor resolución nativa y existen pequeñas diferencias anatómicas entre los dibujos. La cadencia del búho es más pausada (600 ms por ciclo) y la del murciélago más rápida (380 ms). La misma secuencia se utiliza para las mascotas y la fauna nocturna; se respeta movimiento reducido. Accesorios de pie ocultos durante el vuelo hasta tener sus posiciones específicas.

Catálogo HD 20/20, descanso 20/20, vuelo ilustrado 6/6. Completado el aleteo, no las transiciones de despegue y aterrizaje ni la locomoción terrestre. Próximo lote: caminar con movimiento real de patas, empezando por ratón, gato y perro. Después saltos, expresiones e interacciones, muebles PNG independientes, habitaciones y paisaje coherentes con la casa aprobada, jardín y accesorios exclusivos. Mantener el estilo sin contorno negro, conservar los retratos y las funcionalidades, y no confundir maquetas generadas con capturas reales.

## Revisión V41 — locomoción: ratón (2026-12-15)

![Lámina original de cuatro pasos del ratón](referencias/poses-marcha-v41-raton.png)

Se conserva la identidad del ratón V29: orejas grandes rosadas, pelaje gris pardo, vientre crema, cola rosada, ojo marrón y contornos cálidos. En marcha adopta una postura cuadrúpeda más baja que su retrato sentado. Cuatro dibujos independientes: apoyo, pata delantera levantada, impulso y extensión. Textura de acuarela, sin contorno negro ni SVG. El atlas se recorta de una lámina de alta resolución con cuadrícula incorporada y se exporta con transparencia real. Se verifica el acabado sobre fondo oscuro, escala constante, ojo alineado horizontalmente y suelo común; existen pequeñas variaciones pictóricas entre las poses. Ciclo de 600 ms, separado de la trayectoria; se evita el balanceo adicional de la mascota. No se alteran las posturas de descanso o vuelo. Los accesorios de pie se ocultan durante la marcha hasta diseñar anclajes propios. Movimiento reducido respetado.

La lámina de gato/perro no cumple el requisito de ilustraciones aisladas y se descarta; no se marca como implementada. Priorizar a continuación sus ciclos a cuatro patas, conservando el gato tricolor y el perro dorado. El resto del diseño aprobado y las funcionalidades permanecen. El objetivo sigue siendo una casa modular ilustrada con objetos independientes, paisajes coherentes y jardín, sin maquetas estáticas como sustituto de la web real.

## Revisión V42 — gato caminando (2026-12-15)

![Lámina original de cuatro pasos del gato](referencias/poses-marcha-v42-gato.png)

Gato tricolor de pelaje crema, naranja y marrón oscuro, cola erguida y esponjosa, mirada marrón y contornos cálidos. Se mantiene la identidad del retrato y se dibuja una marcha de perfil a cuatro patas, con cuatro posiciones diferentes de las patas y pequeñas variaciones pictóricas. PNG con alfa real, sin SVG, sin ampliar la fuente. Anclaje horizontal de ojo y suelo constante; ciclo de 640 ms sin balanceo corporal redundante. El accesorio se oculta en marcha hasta diseñar anclajes específicos. Reposo, sueño y acción especial se conservan.

Las láminas del perro generadas como carteles se descartan; el cachorro dorado no se sustituye por un perro de manchas o pañuelo. Su ciclo ilustrado sigue pendiente. Progreso de marcha 2/20; continuar con perro y demás especies, manteniendo el nivel de calidad. La casa de referencia sigue siendo el objetivo artístico, no una captura real de la app.

## Revisión V43 — perro caminando (2026-12-15)

![Lámina original de cuatro pasos del perro](referencias/poses-marcha-v43-perro.png)

Cachorro dorado de orejas caídas, pelaje crema y miel, cola esponjosa, mirada marrón y contornos cálidos. Cuatro ilustraciones de perfil a cuatro patas, con variaciones en apoyo, avance e impulso. PNG con alfa real, sin SVG ni ampliación de la fuente. Anclaje horizontal de ojo y suelo constante; ciclo de 680 ms sin balanceo redundante. Pequeñas variaciones pictóricas entre poses. Accesorio oculto durante la marcha hasta diseñar anclajes; la acción independiente de mover la cola sigue pendiente de redibujo. Reposo, sueño y otras acciones permanecen.

La lámina del conejo no es un recurso aislado aprovechable y se descarta. Marcha ilustrada 3/20; continuar con conejo y cobaya. La casa de referencia sigue siendo el objetivo artístico, no una captura real de la app. Mantener el estilo Chibi de acuarela, PNG de alta calidad y el protocolo de documentación incremental.

## Revisión V44 — conejo saltando (2026-12-15)

![Lámina original de cuatro fases del conejo](referencias/poses-marcha-v44-conejo.png)

Conejo crema con orejas rosadas, ojos marrones, cola redonda y textura de acuarela. Cuatro ilustraciones distintas para apoyo, impulso, extensión en el aire y recepción, conservando el estilo aprobado y el retrato anterior. PNG con alfa real, sin SVG ni ampliación de la fuente. Anclaje horizontal de ojo, escala uniforme y elevación dibujada dentro del atlas (0/20/54/0 px), ciclo de 620 ms. El accesorio se oculta durante el salto hasta diseñar anclajes específicos. Reposo, sueño y otras acciones permanecen. La elevación es visual, no una nueva simulación física; hay variaciones pictóricas leves entre poses.

La lámina de cobaya se descarta por no ser un recurso HD aislado. Locomoción ilustrada 4/20; continuar con cobaya, rana y cangrejo y resto de especies. La referencia de casa sigue siendo el objetivo artístico. Mantener el estilo Chibi de acuarela, PNG y el protocolo de documentación incremental.

## Preparación de V45 — revisión de calidad (2026-12-15)

No se han modificado los recursos visuales ni se ha aprobado una nueva ilustración. Se conserva la cobaya tricolor del retrato actual y su marcha provisional. La siguiente lámina debe contener cuatro dibujos independientes del mismo animal, de perfil hacia la derecha, patas cortas con apoyos alternos, cuerpo bajo y redondo, orejas plegadas, sin cola visible, estilo de acuarela/lápiz y transparencia real. No usar una infografía ni simular nuevas poses ampliando o deformando el retrato.

El nuevo importador permite revisar el atlas sobre los dos temas y en GIF antes de sustituir un recurso. Verificar a mano identidad, consistencia de manchas y anatomía, bordes, apoyo de patas, ausencia de saltos involuntarios y cadencia a tamaño real de la app. Las pruebas no certifican calidad artística. Cadencia de cobaya propuesta: 700 ms; ajustar tras revisar. Estado sin cambios: retratos 20/20, descanso 20/20, vuelo ilustrado 6/6, locomoción ilustrada 4/20. Próxima fase: integración de cobaya y luego rana/cangrejo si las fuentes son aprovechables.

## Revisión V45 — cobaya caminando (2026-12-15)

![Lámina original de cuatro pasos de la cobaya](referencias/poses-marcha-v45-cobaya.png)

Cuatro dibujos separados con pelo marrón/naranja/crema, orejas plegadas, cuerpo bajo, patas cortas y sin cola visible. Se conserva el retrato aprobado; el dibujo de marcha muestra un perfil algo más horizontal y textura de lápiz/acuarela ligeramente más naturalista. Apoyos alternos, cabeza alineada horizontalmente y base común a y=466; reducción uniforme .65 de la fuente, sin ampliar. PNG con alfa real, sin SVG ni fondo integrado. Revisado visualmente sobre salvia claro y ciruela oscuro. Cadencia de 700 ms y accesorio de pie oculto durante la marcha, con movimiento reducido respetado. Se observan pequeñas variaciones pictóricas y de silueta entre las poses; el usuario puede revisar el GIF antes de dar aprobación artística definitiva. No se ha redibujado el reposo ni otras acciones.

Progreso: locomoción ilustrada 5/20, vuelo 6/6, descanso 20/20 y retratos 20/20. Rana y cangrejo mantienen sus recursos provisionales. Próxima fase V46: salto de rana, después marcha lateral de cangrejo. Casa, jardín y paisajes definitivos siguen pendientes. Mantener la referencia de casa aprobada y el estilo común del paquete Chibi.

## Revisión V46 — rana saltando (2026-12-15)

![Lámina original de cuatro fases de la rana](referencias/poses-marcha-v46-rana.png)

Rana verde moteada, vientre crema, mejillas rosadas, ojos grandes marrones, contorno cálido y textura de acuarela/lápiz. Cuatro dibujos independientes: agachada, impulso, extensión en el aire y recepción. La vista de salto es más lateral y baja que el retrato frontal conservado; pequeñas variaciones pictóricas entre poses. PNG con alfa real, sin SVG ni ampliación. Anclaje horizontal de ojo, suelo y=478 y elevaciones visuales de 0/24/72/0 px. Cadencia de 720 ms, accesorio de pie oculto durante salto y movimiento reducido respetado. Se revisó la hoja de contacto en fondo claro y oscuro; la elevación no altera la física. Reposo, sueño y otras acciones no cambian. GIF real disponible para valorar el acabado y la cadencia.

Progreso: locomoción ilustrada 6/20, retratos 20/20, sueño 20/20, vuelo 6/6. V47: cangrejo con desplazamiento lateral coherente con sus patas y pinzas; no imponer marcha cuadrúpeda. Pingüino y otras especies siguen pendientes. Mantener el estilo Chibi y las referencias aprobadas de la casa modular, paisajes y jardín.

## Revisión V47 — cangrejo caminando de lado (2026-12-15)

![Lámina original de cuatro fases del cangrejo](referencias/poses-marcha-v47-cangrejo.png)

Cangrejo naranja coral con vientre crema, ojos marrones, sonrisa, pinzas levantadas, contorno cálido y textura de acuarela/lápiz. Cuatro dibujos frontales independientes con cambios en apoyos de patas y pequeñas variaciones pictóricas; el paso es lateral y estilizado, no una marcha cuadrúpeda ni anatomía exacta. Las manchas y el rubor de la nueva lámina son más visibles que en el retrato existente, que se conserva. PNG con alfa real, sin SVG ni ampliación de la fuente; escala .76, anclaje de ojo izquierdo x=199 y suelo y=478, sin elevación añadida. Cadencia de 600 ms sin balanceo redundante; el motor conserva dirección y desplazamiento. Revisión visual sobre salvia claro y ciruela oscuro. Accesorio de pie oculto durante marcha, movimiento reducido respetado; reposo y demás acciones intactos. GIF del atlas disponible para valoración artística.

Progreso: locomoción ilustrada 7/20, retratos 20/20, sueño 20/20, vuelo 6/6. V48: pingüino con pasos cortos y balanceo dibujado. Mantener las referencias aprobadas para casa modular, paisajes y jardín.

## Revisión V48 — pingüino y lotes de arte (2026-12-15)

![Lámina de cuatro pasos del pingüino](referencias/poses-marcha-v48-pinguino.png)

Pingüino de plumaje malva grisáceo, cara y vientre crema, mejillas rosadas, ojos marrones y pico/patas naranjas. Cuatro dibujos separados con los pies alternando apoyo y pequeñas variaciones de alas y postura. El dibujo de marcha tiene alas más abiertas y una silueta algo más estilizada; el retrato aprobado se conserva. Alfa real, sin SVG, sin ampliar la fuente, escala .94, anclaje horizontal de ojo x=269 y suelo y=478. Cadencia 760 ms, sin oscilación CSS redundante. Revisión visual en salvia/ciruela; no se han modificado sueño ni otras acciones. Accesorio de pie oculto durante marcha; anclaje específico pendiente. La galería externa compara los ocho atlas reales a su cadencia y permite alternar fondo, giro y pausa.

El usuario pide agrupar animales. Se intentaron nuevas láminas del cocodrilo y salamandra, pero las respuestas fueron infografías con texto y fondos, no recursos aislados; no se recortan ni se cuentan como integradas. Mantener sus identidades existentes hasta obtener fuentes aptas. El importador por lotes prepara varias especies en una pasada sin aprobarlas automáticamente. Seguir con cocodrilo, salamandra y oso en un mismo lote si las fuentes son válidas. Progreso real: marcha 8/20, retratos 20/20, sueño 20/20, vuelo 6/6. Se conservan las prioridades de casa modular, paisajes y jardín.

## Revisión V49 — cocodrilo caminando (2026-12-15)

![Lámina original de cuatro pasos del cocodrilo](referencias/poses-marcha-v49-cocodrilo.png)

Cocodrilo verde oliva moteado, vientre crema segmentado, dientes visibles, ojo marrón brillante, mejillas rosadas, crestas y cola curvada, contorno cálido y textura de acuarela/lápiz. Cuatro dibujos de perfil hacia la derecha con apoyos alternos y pequeñas variaciones en cola. El cuerpo es algo más alargado y bajo que el retrato, que se conserva. Alfa real, sin SVG ni ampliación de fuente, escala .63, anclaje horizontal de ojo x=350, suelo y=478, ciclo 800 ms sin balanceo CSS redundante. Revisión de contacto sobre fondo claro y oscuro; accesorio de pie oculto durante marcha, movimiento reducido, sueño y otras acciones intactos. GIF y catálogo de nueve atlas reales disponibles para valoración artística.

Las fuentes de salamandra y oso son carteles, no recursos HD aislados; se descartan sin alterar los personajes existentes. Las cifras o rótulos que aparezcan en los carteles generados no son resultados del desarrollo. Progreso real: marcha 9/20 (45 %), retratos 20/20, descanso 20/20, vuelo 6/6. Mantener el trabajo por lotes, la identidad de cada especie y la referencia de casa modular, paisajes y jardín. Próximo objetivo: salamandra, oso y perezoso si las láminas son válidas.

## Revisión V50 — salamandra caminando (2026-12-15)

![Lámina de cuatro poses de la salamandra](referencias/poses-marcha-v50-salamandra.png)

Salamandra de cuerpo marrón oscuro, manchas doradas, ojo marrón brillante, mejilla rosada, vientre cálido y contorno coloreado suave; textura de lápiz y acuarela. Cuatro dibujos independientes hacia la derecha con variación de apoyos y curvatura de cola. Silueta de marcha más horizontal y alargada que el retrato existente (intacto), con pequeñas variaciones pictóricas en manchas y postura. Alfa real, sin SVG ni ampliación, escala .57, anclaje horizontal de ojo x=390 y base y=478, ciclo 740 ms. Revisión visual sobre salvia claro y ciruela oscuro sin recortes visibles; la cola llega cerca del borde izquierdo en dos fotogramas, pero permanece completa. No se altera la física. Accesorio de pie oculto durante marcha hasta disponer de anclajes; movimiento reducido, reposo, sueño y otras acciones conservados. GIF y hoja de contacto reales disponibles para valorar el acabado.

Los dibujos de oso y perezoso no son láminas aisladas válidas y se descartan: no se recortan los carteles ni se cuentan sus afirmaciones como resultados. Progreso real: marcha 10/20 (50 %), retratos 20/20, descanso 20/20 y vuelo 6/6. Mantener el trabajo por lotes, la identidad de cada especie y el arte aprobado. Priorizar oso, perezoso, zorro y pollito; después las especies voladoras en superficie, antes de acciones y casa definitiva.

## V51 — oso: marcha cuadrúpeda (2026-12-15)

- Oso castaño con hocico crema, orejas redondas, cola corta y textura cálida de acuarela/lápiz; cuatro fases dibujadas individualmente, orientadas hacia la derecha. El retrato sentado aprobado no cambia. El ojo lateral de marcha es más grande y el cuerpo más horizontal; conservar la diferencia documentada y solicitar aprobación estética mediante GIF/contacto, no mediante carteles.
- Fuente RGBA 1774 × 887; escala .65 sin ampliar, anclaje horizontal de ojo x=380, suelo y=478, cuatro celdas de 512 × 512, ciclo de 840 ms. El primer ajuste .72 no cabía; descartado. Revisión visual en dos fondos, sin recortes visibles; no se añade salto artificial. Espejo de dirección y movimiento reducido según las reglas existentes. Accesorio de pie oculto durante marcha hasta tener anclajes específicos.
- Lote 1/4: perezoso, zorro y pollito todavía sin láminas válidas. Carteles descartados, no se recortan ni cuentan como sprites. Estado real: 11/20 locomociones (55 %), 20/20 retratos, 20/20 sueño y 6/6 vuelo. Mantener calidad, trabajar por lotes y no inventar integraciones. Pruebas y limitaciones en 01_CAMBIOS.md V51; sin cambios a la dirección artística aprobada de casa, jardín ni interfaz.

## V52 — perezoso, zorro y pollito: locomoción (2026-12-15)

- Perezoso: pelaje marrón cálido, cara crema, máscara oscura y garras claras. Cuatro dibujos independientes en avance bajo y lento, escala .65, suelo y=478, ciclo 1200 ms. Zorro: pelaje naranja, punta de cola y pecho crema, patas oscuras; marcha ligera, escala 1 y ciclo 640 ms. Pollito: plumón amarillo y pico/patas naranjas; pasos cortos, escala 1 y ciclo 520 ms. Todos miran a la derecha y usan el espejo de dirección existente.
- Los retratos aprobados no se sustituyen. Zorro y pollito proceden de una lámina conjunta transparente sin rótulos ni decoraciones, con menor resolución nativa que el perezoso; se extraen componentes separados sin ampliar. Cada ciclo incluye un dibujo de ojos cerrados, por lo que habrá un parpadeo repetido al caminar hasta disponer de expresiones separadas. Se revisó el contacto en salvia y ciruela y se corrigió el anclaje horizontal de las caras; ninguna celda recorta el dibujo. Las diferencias de expresión, proporción y tamaño respecto a los retratos requieren valoración estética en la aplicación. La cadencia del sprite no cambia la velocidad de desplazamiento física.
- Cuatro celdas RGBA de 512 × 512 por especie, sin salto añadido. Accesorios de pie ocultos durante marcha hasta anclajes específicos; movimiento reducido respetado. Fuentes conservadas en referencias y vistas previas reales fuera del parche. Se aceptan tres de tres especies previstas; no se usan carteles. Estado: 14/20 locomociones (70 %), 20/20 retratos y descanso, 6/6 vuelo. Próximas fases: locomoción de aves en suelo y murciélago en superficie/percha sin repetir ni sustituir vuelo; expresiones, acciones y accesorios después. Sin cambio de dirección artística de casa, jardín, fondos o UI.

## V53 — gorrión, paloma y ninfa: marcha con alas plegadas (2026-12-15)

![Lámina original de doce poses de las aves](referencias/poses-marcha-v53-aves.png)

Gorrión marrón y crema con garganta oscura; paloma gris malva con cuello verde iridiscente; ninfa amarilla y gris con mejilla naranja, cresta y cola larga. Doce dibujos separados, cuatro por especie, de perfil derecho con apoyo alterno de patas. Acuarela y lápiz, contornos cálidos, alfa real, sin SVG ni rótulos. La lámina conjunta tiene 1536 × 1024 px; escala de importación 1 (sin ampliar), suelo y=478, anclajes horizontales 320/320/335 px y cadencias 560/660/680 ms. Revisión en salvia y ciruela: no se observan recortes.

Los retratos aprobados y los aleteos permanecen intactos. Las nuevas siluetas de marcha son más pequeñas: primera pose de anchura aproximada 327/335/340 px frente a 436/448/434 px de retrato; la diferencia de altura también es visible. Se conserva la resolución nativa; queda pendiente valorar la transición de escala y las pequeñas diferencias de expresión y plumaje. Accesorios de pie ocultos provisionalmente durante marcha; movimiento reducido respetado. La marcha del gorrión se dibuja como pasos alternos, no salto; la paloma no tiene todavía un ciclo específico de cabeceo. No hay dibujos nuevos de percha, despegue ni aterrizaje. Estado real: 17/20 (85 %); siguiente lote agapornis, búho y murciélago. Sin modificar dirección artística de casa, fondos, jardín ni interfaz.

## V54 — agapornis, búho y murciélago en superficie (2026-12-15)

![Lámina original de doce poses](referencias/poses-marcha-v54-voladores.png)

Agapornis verde con cara naranja, pico crema y cola azulada; búho castaño y crema con penachos y ojos ámbar; murciélago malva con orejas rosadas y membranas parcialmente plegadas. Cuatro dibujos independientes por especie, perfil derecho o tres cuartos, pasos alternos. Acuarela y lápiz, alfa real, sin rótulos ni decoraciones. Fuente RGBA 1536 × 1024, escala 1 sin ampliar, suelo y=478, anclaje horizontal de ojo 320/310/325 px y ciclos 620/800/760 ms. Contacto sobre salvia y ciruela revisado, sin recortes. Retratos y aleteos aprobados intactos; las siluetas de marcha son menores y más laterales; el pico del búho es más oscuro que en el retrato. Evaluar transición de tamaño y coherencia de estilo en la aplicación. La marcha del murciélago es una interpretación chibi con alas parcialmente recogidas, no una percha invertida. Accesorios de pie ocultos provisionalmente durante marcha; movimiento reducido respetado. Locomoción ilustrada 20/20, retratos y sueño 20/20, aleteo 6/6. Todavía faltan expresiones, poses específicas de despegue/aterrizaje y percha, acciones, anclajes de accesorios y arte definitivo de casa, paisajes y jardín.

### 2026-12-15 · V55 — parpadeo sin modificar la silueta

- Primer lote: ratita, gorrión, gato tricolor y perro dorado. Se conserva exactamente el retrato abierto y su contorno alfa; solamente cambia una región pequeña de los ojos (menos del 2,5 % de píxeles por fotograma). Los párpados semicerrados conservan color del ojo y reflejo; los cerrados se retocan localmente con color cálido tomado de la ilustración, sin negro puro. No se usaron las imágenes tipo cartel devueltas por el generador ni se cambiaron poses completas.
- Cadencias respectivas de 5,4, 6,7, 6,2 y 5,8 s, desfasadas por instancia; abierto → semicerrado → cerrado → semicerrado → abierto en unos 240–300 ms. La postura, escala, accesorios y dirección de reposo no saltan al parpadear. No parpadear con el atlas de sueño ni sobre el de marcha/vuelo. Movimiento reducido mantiene abierto. Las estancias conservan su animación habitual y admiten parpadeo si se les solicita reposo.
- Las cuatro láminas son retoques rasterizados de los retratos originales, no dibujos completos independientes. Revisar el semicierre del gorrión y futuros ojos de perfil a tamaño de mascota, también sobre fondo oscuro. No interpretar el cierre como una nueva emoción; alegría, sorpresa, curiosidad, comida y juego quedan pendientes. Pruebas de recursos, Chromium enfocado y smoke correctos; no hay revisión física ni `file://`. Catálogo de parpadeos 4/20, locomoción completa 20/20, vuelo 6/6. Próximo lote: más especies sin alterar los retratos aprobados.

### 2026-12-15 · V56 — seis nuevos parpadeos

Cobaya, conejo, oso, perezoso, pollito y pingüino conservan postura, tamaño, textura, color, contorno alfa y retrato abierto originales. Retoque localizado de ojos semicerrados y cerrados, con tonos de párpado cálidos y duración propia por especie; el perezoso tiene la cadencia más pausada. Los seis atlas nuevos son variaciones rasterizadas de los retratos existentes, no dibujos completos independientes; revisión visual de contacto a tamaño reducido, aprobación estética del usuario pendiente. Los accesorios y poses de acción conservan el sistema previo. Movimiento reducido usa la pose abierta sin animación.

El zorro tiene los ojos cerrados en el retrato aprobado: no fingir un parpadeo ni sustituir ese retrato. Adelantar el pingüino y resolver el zorro con una pose abierta compatible en una fase posterior. Progreso real: 10/20 parpadeos, locomoción, retratos y sueño 20/20 y vuelo 6/6. No se añade emoción independiente ni cambia la dirección artística de casa, paisaje, jardín o interfaz. Siguiente: rana, cocodrilo, salamandra y cangrejo; luego las cinco especies voladoras restantes y el zorro.


### 2026-12-15 · V57 — nueve especies más con parpadeo

Se conserva el retrato aprobado de rana, cocodrilo, salamandra, cangrejo, paloma, ninfa, agapornis, búho y murciélago. Retoques de ojos semicerrados y cerrados, paleta de párpados cálida, cadencias diferenciadas, reposo sin cambios de silueta ni posición; el movimiento reducido mantiene los ojos abiertos. Se revisó el contacto sobre salvia y ciruela y se corrigieron máscaras para reducir restos de iris. Los ojos grandes de rana y búho requieren más superficie de retoque (hasta 5,28 % y 3,20 % de píxeles respectivamente); puede apreciarse un cambio local de textura, no un nuevo dibujo completo. Revisión estética del usuario pendiente. Los GIF se componen de los atlas reales, no son capturas de la web.

Parpadeos 19/20; el zorro conserva su expresión cerrada aprobada hasta disponer de una pose abierta compatible. Se adelanta el lote de las cinco especies voladoras restantes y se reserva la V58 para resolver el zorro y comenzar expresiones diferenciadas, sin confundir parpadeo con alegría o curiosidad. Sin cambios en casa, fondos, jardín, UI, accesorios ni arte de locomoción.

### 2026-12-15 · V58 — menos controles en Inicio y retratos visibles

Se retira la barra de Widgets y Decorar de encima de la casa, sin quitar las tarjetas útiles ni modificar la decoración guardada. Personalización de tarjetas en Configuración; decoración en su editor de Casa y jardín. El menú lateral, la navegación inferior y los perfiles usan los retratos PNG aprobados, fijos, sin borde negro ni recorte de atlas, con tamaño explícito y ajuste a pantallas pequeñas. Se interpreta «no se ve ningún animal en el navbar» como petición de recuperar su visibilidad. Revisión visual con capturas Chromium de ordenador y móvil. Sin alterar la estética Menta y Musgo/Luna y Té ni el arte de la casa.

El zorro conserva su retrato sonriente con ojos cerrados. Su nuevo reposo animado utiliza una variante de ojos abiertos compuesta con su propio dibujo de marcha, adaptada a la cara del retrato y con retoque local de los párpados. La silueta y postura son idénticas. El fotograma cerrado es el original; en movimiento reducido se muestra la variante abierta. No se presenta como una ilustración completamente nueva ni como un catálogo de emociones. Parpadeo 20/20; expresiones independientes pendientes. Revisión estética por el usuario y pruebas físicas todavía pendientes. Véase V58 en historial.

### 2026-12-15 · V59 — emociones sin redibujar el personaje

Primer lote de seis especies: ratita, gorrión, gato, perro, cobaya y conejo. Se conserva el retrato original y su alfa exactamente. Felicidad mediante ojos cerrados curvados hacia arriba, curiosidad mediante desplazamiento leve de la mirada y sorpresa mediante apertura ocular moderada. Los retoques son rasterizados sobre las ilustraciones existentes, no nuevas poses completas ni un rediseño de cara/cuerpo. Paleta de contornos cálida, sin negro puro; mantener accesorios de reposo. No se ha modificado la boca ni el pico. Curiosidad y sorpresa son sutiles, particularmente a 64 px; revisar en contexto antes de aprobar el acabado y no exagerar por defecto. Se muestran durante 0,65–1,1 s en reacciones de las mascotas ambulantes; las habitaciones conservan sus acciones. Movimiento reducido mantiene una imagen estática en interacciones y evita la curiosidad autónoma. Vista previa derivada de los atlas reales sobre fondos claros/oscuros. 6/20 especies con tres variantes emocionales; no confundir con los 20 parpadeos ya completos. El Inicio limpio y avatares de navegación de V58 se mantienen. Siguiente: ampliar expresiones, después comida, juego y acciones específicas.


### 2026-12-15 · V60 — felicidad, curiosidad y sorpresa en las 20 especies

Se completa el lote con oso, perezoso, zorro, pollito, pingüino, rana, cocodrilo, salamandra, cangrejo, paloma, ninfa, agapornis, búho y murciélago. Retoques de párpado feliz, desplazamiento suave de mirada y apertura ocular para sorpresa. 42 variantes nuevas, 60 en total; se conserva el contorno alfa, la postura, la paleta y el retrato aprobado. En zorro se conserva la sonrisa original como felicidad y se usa la pose abierta de V58 como referencia de reposo. Las grandes pupilas de rana y búho requieren una región de deformación más amplia; no se añaden gestos de pico o boca. La diferencia es sutil a tamaño de mascota, y algunas siluetas (reptiles y murciélago) ocupan menos área del lienzo. No confundir retoque facial con animación corporal ilustrada. Contactos y GIF revisados a partir de los atlas reales. El Inicio sin Widgets/Decorar y los retratos visibles del navbar permanecen. Movimiento reducido usa reacción estática sin curiosidad autónoma. Expresiones 20/20 en ambulantes; las habitaciones aún no tienen reacciones autónomas. Siguiente: comer, beber, olisquear, jugar y acciones propias de cada especie. Se mantienen los planes de casa y paisajes definitivos.

### 2026-12-15 · V61 — primeras poses de comida, bebida y olisqueo

Ratita y gorrión se inclinan hacia semillas; gato hacia un pequeño cuenco y perro hacia una galleta. Los cuatro tienen una pose distinta de bebida con cuenco de cerámica claro y azul, y otra de exploración del suelo. Se conserva el estilo acuarela/lápiz con contornos cálidos, transparente y sin rótulos ni fondos. Referencia fuente: `referencias/acciones_v61_lamina.png`. Las doce ilustraciones son independientes entre acciones; cada ciclo de cuatro fotogramas se obtiene por deformación raster localizada, no por cuatro dibujos de masticación independientes. Alineación inferior común, sin ampliar la resolución nativa, sin balanceo global; pequeñas diferencias de silueta/escala respecto al retrato sentado y movimiento facial sutil a tamaño de mascota. Comida y cuencos son elementos del sprite de acción, no muebles independientes del editor. Se oculta el accesorio temporalmente hasta crear anclajes por pose. Las burbujas duran brevemente; no se introducen hambre, sed, penalizaciones ni controles de atención obligatorios. Movimiento reducido muestra la pose fija. Contacto y GIF externos derivados de los atlas instalados, no capturas de la web. Revisión de arte pendiente. 4/20 especies con las tres acciones renovadas; el resto conserva comida provisional. Las habitaciones mantienen su lógica anterior (la cocina hereda la nueva pose de comida en estas cuatro especies). Inicio sin Widgets/Decorar y avatares fijos visibles sin cambios. Próxima tanda: cobaya, conejo, oso, perezoso, zorro y pollito, luego resto del catálogo y juego. Casa ilustrada, paisaje y jardín definitivos siguen pendientes.

### 2026-12-15 · V62 — comida y exploración de cobaya, conejo y oso

Nueve posturas diferenciadas en acuarela/lápiz: cobaya tricolor con hoja verde, conejo crema con heno, oso castaño con frambuesas; bebida con cuenco floral azul y exploración baja con pequeñas marcas. Se usa únicamente la primera lámina transparente (`referencias/acciones_v62_lamina.png`); las dos imágenes tipo cartel de otras especies se descartan. Contorno cálido, alfa real, sin ampliación artificial, suelo alineado y cuatro celdas derivadas con desplazamiento local del hocico. Los GIF se componen de los atlas reales, no son captura de la web. El cuerpo puede cambiar de silueta y escala respecto al retrato en reposo; éste permanece intacto. Los movimientos son sutiles y los cuencos/comida no son objetos de editor independientes. Los accesorios se ocultan durante las acciones de ambulantes hasta disponer de anclajes; movimiento reducido conserva una pose fija. Revisión estética por el usuario pendiente. Siete de veinte especies con acciones propias (21/60); perezoso, zorro y pollito pendientes. Sin modificación del Inicio limpio, avatares visibles, casa, paisajes o jardín.


### 2026-12-15 · V63 — perezoso, zorro y pollito

Nueve poses en acuarela/lápiz: perezoso con hoja, zorro con frutos rojos y pollito con semillas; bebida con cuenco floral azul y exploración con postura baja. Fuente transparente `referencias/acciones_v63_lamina.png`; no se sustituyen retratos aprobados. Cuatro celdas por acción derivadas por deformación local del hocico/pico, sin ampliación artificial; el movimiento es sutil y hay cambios de silueta respecto a reposo (pollito más redondeado al inclinarse). Cuencos integrados en dibujo, no muebles independientes; ocultación temporal de accesorios y pose fija con movimiento reducido. Contacto y GIF externos derivados de los atlas instalados. Revisión artística del usuario pendiente. 10/20 especies (30/60 acciones). Se conservan Inicio sin Widgets/Decorar y avatares visibles, casa y paisajes existentes. Próximo: reptiles, cangrejo y pingüino; después aves restantes.


### 2026-12-15 · V64 — acciones de rana, cocodrilo y salamandra

Nueve nuevas poses en acuarela/lápiz: rana y salamandra con insecto, cocodrilo con bocado; cuencos florales azules y posturas de investigación bajas. Fuente `referencias/acciones_v64_lamina.png`, recorte transparente revisado sobre fondos claros/oscuros. Se conservan retratos, siluetas de reposo y demás acciones anteriores. Cuatro celdas por acción derivadas de una ilustración mediante deformación localizada; sin ampliación artificial. Movimiento sutil, cuencos integrados y accesorios ocultos temporalmente, movimiento reducido estático. Son gestos de fantasía, no una simulación de necesidades biológicas ni de cuidados reales. Se descartan dos láminas que incluyen vegetación, piedras o suelo; no recortar decoraciones como recursos de mascotas. Revisión artística del usuario pendiente. 13/20 especies (39/60 acciones). Se conservan Inicio limpio, avatares visibles y casa y paisajes existentes. Cangrejo y pingüino siguen pendientes, luego aves restantes.
