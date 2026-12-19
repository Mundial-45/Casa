# Mi Reforma · Instalaciones de la vivienda

## Versión 2.14.0 · Planos por sistema

Abre **Instalaciones → Planos por sistema** o pulsa **Planos por sistema** en la barra de Luz y agua. Elige la estancia y una de las cuatro vistas.

| Vista | Identificación | Lectura |
|---|---|---|
| Electricidad | E1, E2… | Tomas, mandos, luces y cuadro. Las líneas de luz se distinguen por el trazo discontinuo. |
| Internet · RJ45 | R1, R2… | Tomas, equipos y puertos indicados. La leyenda distingue categorías de red. |
| Agua | A1, A2… | Fría en azul continuo y caliente en rojo discontinuo. También hay capas independientes. |
| Desagües | D1, D2… | Saneamiento en violeta con trazo de raya y punto. |

- La posición real del punto es el círculo, no la etiqueta. X se mide desde la izquierda, Y desde arriba y H desde el suelo, en centímetros. El plano indica las dimensiones y una escala gráfica.
- L1, L2… corresponden a los recorridos de la lámina. La longitud incluye tramos verticales. La tabla añade referencias de extremos cuando coinciden de forma inequívoca en el plano. Un contacto geométrico no certifica una conexión.
- Pulsa una línea, una etiqueta o una fila para resaltarla. Usa **Ver todo** para eliminar el resaltado. Activa o desactiva nombres, muebles y longitudes. En el móvil la selección acerca la vista. Pulsa Ajustar para volver al encuadre general.
- **Cuatro planos · PDF** prepara las cuatro vistas de la estancia. Pulsa Imprimir / Guardar PDF. Una tabla larga puede necesitar hojas adicionales. Para una sola capa utiliza directamente Imprimir / Guardar PDF o los botones SVG y PNG. DXF conserva los ejes, los círculos de posición y el perímetro en milímetros.
- Las láminas por sistema representan líneas dibujadas y aceptadas. El informe eléctrico mantiene además las propuestas y el cuadro provisional identificados. En planos muy densos pueden abreviarse los rótulos o indicarse referencias únicamente en la tabla. Divide por capa y comprueba los trazados superpuestos mediante el resaltado.

Se verificaron los cuatro sistemas con una cocina de demostración en ventanas de 1400 y 390 píxeles. La impresión A4 del ejemplo produjo cuatro páginas con márgenes de 10 mm. Es una demostración de lectura y no un diseño constructivo.

## Versión 2.13.0 · Estudio técnico de instalaciones

En **Plano 2D → Ficha de obra → Estudio técnico** hay seis hojas imprimibles. Electricidad muestra el conjunto de la vivienda. Las demás hojas siguen la estancia elegida. Los campos modificados se guardan en el proyecto. El seguimiento de obra solicita una nueva revisión si cambian los parámetros técnicos.

### Electricidad

En Cuadro y circuitos indica el circuito, la potencia de cada receptor, las fases, la tensión, los factores, la resistividad, la sección, el diferencial, el PIA y la intensidad admisible corregida Iz. Comprueba los recorridos aceptados y distingue la medida máxima de la longitud manual. Si faltan rutas no se puede determinar la longitud completa.

La previsión monofásica de cobre a 230 V calcula una sección por caída resistiva con la intensidad del PIA, el 3 % sin compensación y la longitud mayor entre la manual y la máxima medida disponible. Redondea hacia arriba a una sección del catálogo que cubra también la referencia básica del circuito. No aplica automáticamente la propuesta. La caída del proyecto utiliza los parámetros indicados en el cuadro. La aplicación compara demanda, PIA e Iz y señala datos ausentes. No deduce la intensidad admisible de las condiciones de montaje, no resuelve selectividad, cortocircuito, protección completa de personas ni todas las variantes de circuitos. Ver [REBT, especialmente ITC-BT-19, 22, 24 y 25](https://www.boe.es/buscar/act.php?id=BOE-A-2002-18099).

### Agua y evacuación

En Editar caudales, diámetros y presión introduce datos por toma. Si no has indicado caudal se propone la referencia del aparato doméstico reconocido. Se compara velocidad y presión final. Para la comparación de cuatro diámetros usa interiores disponibles de fabricante y selecciona material y clase de presión. Las pérdidas son una aproximación de Darcy-Weisbach con coeficientes constantes y agua de densidad aproximada 1000 kg/m³. Revisa las pérdidas de los accesorios y el tramo común. Se excluyen del cálculo de diámetro de colector las estancias con desagües no clasificados. El colector es una hipótesis de agrupación de la estancia y no un enlace dibujado. Hay que estudiar las derivaciones largas y los aparatos especiales. No se resuelve una red completa en simultaneidad. Ver [DB-HS 4 y 5](https://www.codigotecnico.org/pdf/Documentos/HS/DBHS.pdf).

### Rozas y vista 3D

Declara para cada cara el soporte, su espesor y las dimensiones de corte en mm. La profundidad debe incluir cualquier perforación alcanzada. El control geométrico utiliza el perímetro rectangular y los volúmenes del plano. Contrasta algunos límites ordinarios de la tabla 4.8 del [DB-SE-F](https://www.codigotecnico.org/pdf/Documentos/SE/DBSE-F.pdf) para fábrica maciza o perforada. Revisa bandas de forjado, dimensiones, proximidad entre verticales y a huecos, anchura acumulada y posibles interferencias. No se evalúan cargas, resistencia residual, armaduras, la otra cara, huecos ocultos ni todos los encuentros y excepciones. El sistema no autoriza cortes. Solicita revisión estructural antes de intervenir.

Abre Examinar en 3D para ver las envolventes de rozas con medidas, los obstáculos y los mecanismos. Desactiva Rozas u Obstáculos para aislar capas. Las medidas se proyectan desde las caras del plano. Los volúmenes, embellecedores y anillos de tubería son gráficos y no determinan por sí mismos las piezas que comprar.

### Recorridos comunes, despiece y corte

- La unión de intervalos combina ejes de la misma familia, modalidad, pared y cota. Se conserva el metraje de cada línea. Compartir una roza o canaleta requiere validar agrupación, espacio y separación antes de decidir.
- Despiece cuenta uniones intermedias en rectas según barra comercial, fijaciones de superficie por distancia introducida, marcos, cajas y llaves. Los encuentros de tres direcciones de igual red y diámetro gráfico generan posibles tes para verificar. Revisa el listado y elige Incluir piezas de esta estancia para incorporarlas a Compras. Los nudos múltiples quedan fuera del presupuesto.
- Corte de barras trabaja en mm. Usa primero los cortes mayores y ajusta cada resto en la barra disponible más ajustada que lo admita. Separa familias y modalidades. Para aprovechar recortes entre líneas de la misma familia indica un perfil común, solo si las piezas son compatibles. Sin perfil cada línea se calcula aparte. La pérdida se descuenta entre piezas. El resultado no es un óptimo garantizado. Verifica encajes, cortes de extremo, radios y tolerancias. No sumes el plan de barras a metros ya presupuestados.

### Pruebas específicas

Los casos reproducibles están en tests/tecnico.py y tests/despiece.cjs. Incluyen pantallas de 1550 y 390 píxeles, guardado, PDF, selección de rozas en 3D, advertencias, solapes y conservación de longitudes en el corte. Son proyectos de ensayo. No certifican una obra ni sustituyen mediciones y decisiones de los profesionales responsables.

## Versión 2.12.0 · Ficha de obra

En Plano 2D pulsa **Ficha de obra**. En móvil está al principio de la barra. Los cinco apartados permiten seguir una estancia desde la toma de medidas hasta la revisión antes del cierre.

1. **Estancia** reúne perímetro, superficie bruta, puntos, posición, altura y tramos dibujados. Localizar selecciona el elemento en el plano. El estado Manual requiere comprobar la conexión. Un recorrido propuesto no se añade a la compra hasta aceptarlo.
2. **Acabados y costes** muestra superficies de techo, suelo y pintura por pared. Desglosa las partidas de la estancia y sus importes antes de descontar existencias. La estimación redondea por separado. No sumes las fichas para comprar. Usa el cálculo consolidado, que incluye los conceptos generales y aplica el stock una sola vez.
3. **Revisión general** agrupa incidencias de la vivienda y ofrece acceso a las herramientas de corrección. Revisa circuitos, asignación de puertos, recorridos, interferencias y conexiones. Un mismo punto puede tener varios avisos.
4. **Compras** permite cambiar entre las instalaciones y todos los capítulos, actualizar cantidades disponibles y precios unitarios, filtrar faltantes y exportar las partidas pendientes en CSV. Los precios de catálogo son orientativos. Un precio cero se identifica como pendiente cuando falta material. No es un presupuesto contractual.
5. **Seguimiento** guarda notas y cinco comprobaciones por estancia. Al detectar cambios en la geometría, los recorridos o el cuadro, pide repetir la revisión y conserva el texto. El control es manual y no acredita que se hayan realizado pruebas físicas.

### Alzados

En Estancia abre **Alzados con cotas**. El plano numera los puntos de izquierda a derecha mirando cada pared desde dentro. Incluye cotas en centímetros, altura nominal, huecos reconocidos, símbolos, leyenda por servicio y mediciones de la cara. Las derivaciones separadas de la pared se consultan en 3D. Una bajada de esquina puede aparecer en dos caras. Para comprar consulta el cómputo consolidado. Exporta una cara en SVG o PNG, o imprime las cuatro en PDF.

### Comprobaciones y límites

Se comprobaron vistas de 1500 y 390 píxeles, localización de puntos, avisos de cambio, CSV, existencias, precios, notas, SVG, PNG, PDF e intercambio de proyecto entre perfiles limpios. La aplicación Windows conserva el perfil de la versión anterior. Los ensayos se hicieron con datos de prueba. En pantallas pequeñas las tablas se desplazan horizontalmente. Las vistas de pared son esquemas a altura nominal y no levantamientos exactos de cubiertas inclinadas. Las dimensiones disponibles dependen del plano introducido. Continúan las limitaciones técnicas descritas en el historial.

## Versión 2.11.0 · Instalaciones por tramo

Abre Plano 2D → Luz y agua.

- **Instalaciones 3D** muestra las rutas dibujadas, las aceptadas y las propuestas viables. Las propuestas son translúcidas. Selecciona Todo, Electricidad, Tuberías o RJ45. Pulsa una línea o elígela en el desplegable para resaltar el recorrido. La lista muestra los extremos X, Y y altura sobre el suelo en cm, la pared y los metros de cada segmento. Vuelve a seleccionar un punto para quitar el resaltado. Usa el corte horizontal para examinar una altura y el selector de planta para ver el edificio completo.
- **Recorridos de la vivienda** permite aceptar propuestas para incluirlas en el presupuesto y en los totales. Una instalación sin origen, paso o subida viable puede quedar desconectada. La vista 3D de recorridos usa los orígenes reales del proyecto. Ver cables también dispone de una previsualización orientativa con cuadro provisional.
- **Cuadro y circuitos** permite indicar ramal, fases, sección, PIA, identificador del diferencial, designación del cable y protección mecánica. La cifra ID identifica un diferencial, no indica su sensibilidad.
- **Metros y protecciones** separa trayectos y conductores por función, sección y referencia. El total incluye exclusivamente líneas dibujadas y aceptadas. El detalle también muestra propuestas identificadas. Imprime o guarda como PDF. Las longitudes de fase, neutro y PE son una previsión monofásica de tres conductores sin retornos. No sumes tres veces el trayecto al comprar cable multiconductor. Los tramos manuales sin asociación no permiten deducir el circuito. Las referencias de tubo y magnetotérmico proceden de la tabla 1 de la [ITC-BT-25](https://www.boe.es/buscar/act.php?id=BOE-A-2002-18099). Verifica con un profesional las condiciones reales, ocupación, aislamiento, agrupación, secciones y protecciones antes de ejecutar.
- **Enchufes dobles** agrupa automáticamente parejas de pequeños equipos compatibles de uso general o de cocina. El criterio de diseño es hasta 60 cm entre centros y hasta 75 cm de la misma pared, sin huecos u obstáculos detectados. Conserva aparatos de circuito específico, tomas manuales y trazados individuales. Al separarlos se recuperan tomas simples. Revisa la carga conjunta y la altura. La distancia es una preferencia de diseño, sin carácter reglamentario.

### Casos comprobados

Monitor y consola con separación posterior, lavadora y lavavajillas independientes, filtros y selección 3D de propuestas, persistencia de los datos del ramal, PDF y cálculo de 3 m horizontales más 1,10 m verticales. Resultado de 4,10 m por conductor y 4,51 m con margen del 10 %. Los ensayos emplean proyectos de prueba y un navegador de 390 px para la comprobación móvil. Permanecen las limitaciones técnicas detalladas en el historial.

## Versión 2.10.0 · 18 de diciembre de 2026

El registro de versiones anteriores se conserva a continuación como historial. Este apartado resume la comprobación más reciente. La rama principal incorporaba la PR 3. Se recuperó de 20c1f23 la vista de cables incluida en el EXE 2.9.1.

### Uso

1. En Plano 2D abre Luz y agua. Arrastra una toma a 12 cm o menos del borde para ajustarla. Alt al arrastrar permite separarla. Las flechas desplazan 1 cm y Mayús con flechas 20 cm. Usa X, Y, Altura y Mover a pared para precisar. Duplicar o Ctrl+D crea otro punto con identificador independiente.
2. En Recorridos de la vivienda revisa origen y destino. Pared y canaleta siguen el perímetro rectangular, con ramales hacia una pared próxima. Techo y falso techo requieren cubierta plana. El segundo utiliza el centro del descuelgue configurado. Suelo usa la cota cero y Mixta admite pasos interiores. Los trazados gestionados antiguos sin modalidad mantienen el algoritmo mixto. Cambiar la modalidad devuelve la ruta a propuesta. Acepta para recalcular y presupuestar. Si no hay paso viable, comprueba los huecos, el origen, los pasos entre estancias y las subidas. Revisa las interferencias antes de ejecutar.
3. En el mismo panel consulta la guía de obra y los cuatro alzados esquemáticos. Indica el margen de compra del proyecto. Las conducciones son estimaciones independientes por ramal. El recuento de giros no define las piezas finales. Revisa los precios pendientes y los materiales que se pueden compartir.
4. En Red configura origen, puerto, Cat 5e, 6 o 6A, presupuesto PoE en W por origen y consumo por destino. Cero indica un equipo sin PoE. La suma directa excluye pérdidas. El cable elegido y la categoría física de la toma deben comprobarse por separado.
5. En Planos por estancia elige iluminación, enchufes, cuadros o canalizaciones además de las capas generales. Imprime los alzados a PDF. Para otras capas utiliza las exportaciones del panel de planos.

### Registro de pruebas

Pasaron los 20 programas de tests con Python 3, Playwright Chromium y Node en Windows. Las pruebas incluyen escritorio sin red con proyecto de muestra de la versión 2.9.1, recuperación, pruebas táctiles a 390 px, seis modalidades, tres redes, alturas, duplicación, deshacer y rehacer, interferencias, cuadro, unifilar, red, WebGL, dosier, PDF, SVG, PNG, DXF y XLSX. El lanzador se abrió en Edge con --prueba-visual en un perfil temporal. No se usaron proyectos personales. Para reproducir las exportaciones instala también openpyxl y ezdxf. Activa PYTHONUTF8=1 al ejecutar en Windows.

### Pendiente de validación o desarrollo

- Móvil físico, proyectos personales, rendimiento en viviendas grandes, actualizaciones de la caché en navegadores ya instalados y cobertura de todas las combinaciones de edición.
- La trayectoria 2D no resuelve rozas dentro del espesor real, cargas estructurales, distancias reglamentarias, todas las interferencias verticales ni pendientes continuas. Hay que declarar los pasos. Los trazados manuales requieren revisión. Los mandos solo estiman la canalización hacia el cuadro.
- No se dimensionan automáticamente todas las protecciones, maniobras, tierras, accesorios hidráulicos, piezas compartidas, fijaciones ni los enlaces PoE. Las tomas dobles de red se modelan como dos destinos. No todas las láminas disponen de todos los formatos. Los alzados usan altura nominal.
- Referencias españolas de consulta [REBT](https://www.boe.es/buscar/act.php?id=BOE-A-2002-18099), [CTE DB-HS](https://www.codigotecnico.org/DocumentosCTE/Salubridad.html) e [ICT](https://www.boe.es/buscar/act.php?id=BOE-A-2011-5834). La guía y las estimaciones requieren revisión profesional. No certifican cumplimiento.
- El EXE requiere Edge y .NET Framework y carece de firma digital. El diseño local puede utilizarse sin conexión. Los enlaces y servicios externos requieren Internet.

## Historial anterior

## MiReforma Ver-2 para Windows

Abre **MiReforma Ver-2.exe**. El lanzador utiliza Microsoft Edge y .NET Framework en Windows. Lleva la aplicación dentro y no necesita un servidor local. Los recursos y el perfil de Edge de esta versión se guardan en %LOCALAPPDATA%\MiReforma-Ver-2. La versión anterior conserva su propio perfil. Las operaciones que requieran servicios externos siguen necesitando conexión.

Para llevar un proyecto de una versión a otra, abre MiReforma.exe, elige el proyecto y pulsa **Guardar archivo**. En Ver-2 pulsa **Abrir archivo** y elige el JSON. Repite con cada proyecto. Guarda las copias JSON en una carpeta de documentos. El lanzador repone el HTML y los iconos al abrirse, sin sustituir el perfil. No se ha migrado ningún proyecto personal de forma automática.

La versión 2.9.1.0 se ha construido con un lanzador nuevo a partir del código de desarrollo. Se identificaron en el EXE anterior el HTML integrado y el uso de Edge. No se disponía del código fuente original de su lanzador. Esta compilación carece de firma digital.

Para compilar otra copia en Windows desde el código descomprimido usa Python 3 y el compilador de .NET Framework 4. Ejecuta `python windows/compilar.py dist`. El proceso se detiene si ya hay un EXE con el mismo nombre en esa carpeta. Con Playwright y Chromium instalados se prueba mediante `python tests/escritorio.py "dist/MiReforma Ver-2.exe"`.

Se comprobó la extracción mediante el propio EXE. En Chromium sin conexión se exportó un proyecto de ejemplo desde el HTML del EXE anterior, se importó en el de Ver-2, se recargó y se exportó otra vez. Se compararon nombres, medidas, tipos y posiciones de muebles. Se comprobó el cuadro. Falta validar el arranque interactivo en la ventana nativa de Edge y los proyectos personales reales.

## Probar la versión web

Descomprime Casa-desarrollo.zip en una carpeta nueva. Para una prueba rápida abre index.html. Para activar la PWA en Windows con Python instalado, abre una terminal en la carpeta y ejecuta `python -m http.server 8000 --bind 127.0.0.1`. Visita http://127.0.0.1:8000/ en Edge o Chrome. Carga la página con conexión antes de desconectarte. Si ya tenías una versión abierta, cierra las pestañas de esa dirección y vuelve a entrar. Cada dirección y perfil de navegador tiene su propio almacenamiento. Conserva una exportación JSON de tus proyectos antes de probar esta versión.

## Cuadro y circuitos

Abre Plano 2D → Luz y agua → Cuadro y circuitos. Clasifica los puntos y escribe la potencia de cada uno en W. Para separar dos ramales C4 elige C4 en las dos filas, asigna ramal 1 a la primera y 2 a la segunda. C4 y C4.2 admiten valores independientes de ID, PIA y sección. Los puntos antiguos sin número conservan el ramal 1. Los ajustes del ramal se guardan por proyecto y se recuperan si vuelves a utilizar su número.

El esquema y el dosier suman las potencias indicadas. Los datos ausentes se declaran pendientes. Los avisos de agrupación son parciales, basados en la [ITC-BT-25, apartado 2.3 del REBT](https://www.boe.es/buscar/act.php?id=BOE-A-2002-18099) para vivienda unifamiliar. En Capacidad del cuadro indica los módulos disponibles, los módulos generales incluidos los diferenciales y los módulos de cada ramal. El resumen calcula el espacio libre o faltante. En Estimación por ramal elige monofásico o trifásico equilibrado e introduce tensión, factor de potencia, factores de simultaneidad y utilización y resistividad del cobre a la temperatura considerada. No hay valores eléctricos precargados. La longitud manual de ida prevalece sobre la mayor longitud de los trazados automáticos aceptados del ramal. Vacíala para volver al dato del plano. El dosier y la impresión recogen los resultados.

La estimación de demanda supone factores comunes para cada ramal. La caída resistiva usa la intensidad nominal del PIA y la sección introducida. Se muestra un aviso si supera la referencia del 3 % de la ITC-BT-25 §3. La [Guía BT, anexo 2](https://industria.gob.es/Calidad-Industrial/seguridadindustrial/instalacionesindustriales/baja-tension/Documents/bt/guia_bt_anexo_2_sep03R1.pdf) desarrolla las hipótesis de cálculo. Faltan reactancia, balance real por fases, temperatura calculada, comprobación térmica, cortocircuito y compensaciones. No se dimensionan protecciones ni se valida la instalación. Introduce los valores definidos por el profesional.

## Recorridos de la vivienda

1. Coloca las estancias en Casa completa. Para conectar dos estancias contiguas de una misma planta sus bordes deben coincidir. Para una conexión vertical debe haber superficie común con la planta inmediatamente superior.
2. En Luz y agua coloca un origen y un destino compatibles, por ejemplo un cuadro y un enchufe. En la fila Rutas coloca Paso sobre el borde común, fuera de las esquinas. Ajusta X o Y a 0 o al extremo de la habitación. Si el paso no coincide con otra estancia, el programa no crea una abertura.
3. Coloca Subida en la estancia inferior dentro de la zona compartida. Introduce el espesor de forjado en cm. Si queda en cero, la altura entre plantas se estima con la altura de la estancia inferior. Cada cambio de planta necesita un paso. Puedes poner varios pasos para ofrecer alternativas al buscador.
4. Usa Bloqueo para excluir un cuadrado de 50 × 50 cm. Los tabiques, pilares, escaleras, huecos, vigas identificables y muros independientes se tratan como obstáculos rectangulares en planta. Un muro independiente que cubra el paso lo bloquea. Puertas y ventanas no se consideran pasos de instalaciones.
5. En Recorridos de la vivienda revisa origen, destino y longitudes. Acepta una propuesta o todas las viables. Rechazar retira el recorrido gestionado. Reconsiderar permite proponerlo otra vez. El plano general representa las propuestas disponibles con líneas discontinuas. Si una ruta aceptada queda bloqueada, se retira de las mediciones y se intenta de nuevo cuando cambia la geometría.
6. Para modificar una ruta mueve sus puntos o pasos. Arrastrar un vértice o editar la altura de un tramo gestionado convierte la ruta en manual. Sus subidas se guardan como desplazamientos verticales fijos. Revisa las uniones al editarla. Los trazados anteriores se conservan y no se recalculan con A* automáticamente. Para sustituir uno conserva una copia, retíralo y solicita otra propuesta.
7. Al activar Luz y agua en un proyecto se vinculan las nuevas sugerencias a sus aparatos compatibles. Se respeta un punto manual cercano. Quitar un punto sugerido guarda el descarte para ese equipo. Recuperar sugerencias descartadas restaura las de la estancia. Si borras el aparato, desaparecen sus puntos vinculados. Revisa las líneas manuales que hayan quedado sin conectar.

## Vista 3D e interferencias

En Luz y agua abre Instalaciones en la vivienda 3D. Cambia de planta, activa las capas disponibles y oculta las paredes de las estancias. Arrastra para girar y usa la rueda para acercarte. Pulsa sobre un punto o elígelo en la lista, modifica X, Y o altura en cm y pulsa Aplicar. En las líneas se puede modificar el diámetro de dibujo. Los valores iniciales sirven para visualizar el modelo. Sustitúyelos por medidas reales antes de interpretar una holgura.

Revisar interferencias muestra la menor distancia entre dos trazados de una estancia descontando los radios. Un valor negativo indica solape geométrico. Plano y 3D sitúan una marca en el encuentro. Se mantiene la tabla anterior de cruces proyectados. El límite visual de 10 cm carece de valor reglamentario. El dosier integra los informes, el cuadro y las mediciones.

## Ver-2 · revisión 2.9.1

En Instalaciones → Plano eléctrico y cables, el informe comienza con los recorridos por planta. También puedes pulsar Ver cables en Luz y agua. Los recorridos guardados son continuos y las propuestas discontinuas. Si no existe cuadro, se indica una ubicación provisional. La vista previa busca pasos y subidas y muestra las tomas sin recorrido. Las propuestas no modifican el proyecto ni sus mediciones. Confirma la distribución con el instalador. Pruebas en tests/cables.py.

## Ver-2 · revisión 2.9.0

El menú Instalaciones permite abrir los planos eléctrico, de agua, de red y de climatización y la vista de todas las plantas. Ampliar plano oculta las columnas laterales. Mostrar paneles recupera el catálogo y el inspector. Archivo reúne los controles de proyecto, guardado e impresión. Los controles del muro común están a la derecha en Casa completa. Las pruebas de espacio y de acceso a los planos están en tests/espacio.py.

## Ver-2 · revisión 2.8.0

Los aparatos compatibles generan tomas al colocarlos, sin abrir Luz y agua. Los lavabos y fregaderos reciben agua fría, caliente y desagüe. La lavadora recibe agua fría, desagüe y alimentación. Los televisores reciben electricidad y RJ45. Revisa los símbolos en Luz y agua. Los puntos manuales próximos se conservan. Puedes descartar o recuperar los generados.

En Luz y agua → Topología y puertos, las tomas RJ45 automáticas usan el primer router de la primera planta o, en su ausencia, el de una planta inferior. Los routers de segunda planta y ático tienen una toma RJ45 de entrada. Las asignaciones explícitas se respetan. Los enlaces son lógicos. Revisa los puertos y confirma pasos, subidas y recorridos en el editor. Los símbolos son una previsión de proyecto. Prueba en tests/tomas.py.

## Ver-2 · revisión 2.7.0

En Casa completa, los proyectos con perímetro fijo y estancias contiguas en fila muestran muros comunes con flechas verdes. Arrastra la flecha o escribe la posición en centímetros desde la cara exterior izquierda. Revisa los muebles y las instalaciones después de desplazar un tabique.

Editar baño / estancia abre el editor de estancias interiores desde cualquier planta. Los cuatro bordes ajustan el perímetro y el centro traslada el conjunto. Las medidas incluyen tabiques. El mobiliario independiente permanece en su sitio. Revisa la puerta, el grosor y la vista previa antes de guardar. Usa Deshacer para recuperar el estado anterior.

El lanzador de Windows puede incorporar una copia de proyecto local desde proyecto-pendiente.json en la carpeta de datos de la aplicación. La copia se identifica con un identificador de entrega y se añade una sola vez. Los proyectos privados no se incluyen en el repositorio ni se compilan en el programa.

## Ver-2 · revisión 2.6.0

En ChatGPT · Ajustar medidas, el asistente local reconoce órdenes predefinidas sin conexión. Elige la estancia o un objeto, escribe la petición y pulsa Revisar petición. Comprueba los valores antes de aplicar. Ejemplos: «3,5 x 4 m», «ancho 350 cm», «laterales 80 cm y 110 cm, cumbrera 3,5 m», «mueve 20 cm a la derecha», «añade baño de 2 x 1,5 m». Para crear estancias o muros se abre el editor. Los muebles mantienen sus dimensiones al cambiar la estancia. No redimensiona grupos ni redistribuye instalaciones. Revisa las posibles interferencias y usa Deshacer si hace falta. Pruebas en tests/medidas.py.

## Ver-2 · revisión 2.5.1

ChatGPT funciona mediante copia manual. No hay integración de pago ni campo de clave de OpenAI. Prepara la consulta, incluye el resumen solo si quieres y pega el texto en ChatGPT o Codex. Puedes pegar la propuesta JSON en Mi Reforma y revisar las medidas antes de crear un muro o estancia. Gemini permanece independiente.

## Ver-2 · revisión 2.5.0

ChatGPT tiene un botón propio junto a Gemini. Introduce una clave de API de OpenAI en el panel para usar GPT-5.4 mini. Se usa desde el navegador en memoria de sesión. La API puede generar costes. Usa una clave personal en un dispositivo de confianza. El historial es temporal por proyecto. El envío del resumen del plano es opcional y se puede revisar antes de enviarlo. Las propuestas de muros y estancias se abren en el editor para su revisión y confirmación. Las peticiones de nuevas funciones pueden copiarse a Codex. No hay acceso directo al repositorio desde el chat. Prueba con API simulada en tests/chatgpt.py.

## Ver-2 · revisión 2.4.3

En plantas con escaleras superpuestas se da prioridad a la escalera actual. La bajada solo se marca en la zona libre del plano. En 3D se conservan el hueco y los peldaños inferiores y se omite la barandilla inferior cuando las huellas coinciden total o parcialmente.

## Ver-2 · revisión 2.4.2

La planta inmediatamente superior muestra la bajada de la escalera. Para moverla o quitarla, edita la escalera de origen. En Casa completa comprueba que las plantas coincidan en posición. El hueco rectangular ocupa toda la huella de la escalera y se recorta en el suelo 3D del nivel superior. Es una representación visual y no descuenta materiales del presupuesto.

En Plano 2D o Casa completa pulsa + Muro interior. Elige el espacio, la orientación, el largo, el grosor, la altura y las distancias desde la izquierda y desde arriba. El dibujo libre conserva grosor y altura. El muro pertenece a la estancia y puede seleccionarse para editarlo o quitarlo. Pruebas en tests/muros.py y tests/escaleras.py.

## Ver-2 · revisión 2.4.1

En el ático a dos aguas se pueden editar la cumbrera centrada y las dos alturas laterales en metros. Las etiquetas cambian según el eje. Los proyectos anteriores usan la misma altura a ambos lados hasta que se editen. La sección, el techo interior, el volumen y la superficie inclinada usan las tres cotas. La cubierta exterior automática sigue siendo independiente. Prueba en tests/atico.py.

## Ver-2 · revisión 2.4

En Plano 2D o Casa completa pulsa + Crear estancia en hueco. Arrastra entre esquinas o introduce X, Y, ancho y fondo en cm. Dentro de una estancia las coordenadas parten de su esquina superior izquierda. Selecciona baño, pasillo, habitación u otro uso, cambia el suelo, el grosor de los tabiques y el acceso. La puerta automática busca un lado interior de al menos 90 cm. En Pasillo se propone un espacio abierto. En Casa completa el dibujo dentro de una habitación activa la edición interior. En un hueco libre crea una habitación independiente.

Las divisiones interiores se representan como una zona de suelo con nombre y tabiques editables dentro de la estancia original. Se conserva la superficie de la planta. Las zonas nuevas deben ocupar huecos rectangulares libres de zonas previas. Los tabiques nuevos se comprueban contra los objetos de la estancia. Revisa los recorridos y los giros de puertas. Deshacer revierte la creación completa. Al aplicar la primera división del proyecto en la sesión se solicita al navegador la descarga de una copia JSON de la biblioteca. Comprueba la carpeta de descargas. El perfil de usuario se conserva entre versiones.

Prueba reproducible con python tests/estancias.py. Respaldo de partida en backup/ver2-fcaff82.

## Ver-2 · revisión 2.3.2

Guardar biblioteca descarga los proyectos del perfil actual en un único JSON. Abrir archivo acepta esa biblioteca, el archivo de recuperación o un proyecto individual. Al abrir una biblioteca elige las copias legibles y pulsa Añadir selección. Si un nombre ya existe, se añade un sufijo numerado. Cancelar conserva la selección de proyecto anterior. Un archivo JSON ilegible en su totalidad requiere reparación. La prueba tests/recuperacion.py cubre exportación, cancelación, restauración selectiva con registros dañados y persistencia de instalaciones. Respaldo anterior en backup/ver2-3ab462f.

## Ver-2 · revisión 2.3.1

Al abrir la aplicación se recuperan individualmente los proyectos legibles. Se conserva el proyecto activo si puede recuperarse. Si falla, se abre el primero recuperado. Descargar datos anteriores conserva el archivo original completo, incluso después de volver a abrir el programa. Cerrar aviso oculta el acceso desde ese aviso. Un JSON ilegible en su totalidad requiere reparación externa. La prueba tests/recuperacion.py cubre una biblioteca con dos proyectos del mismo nombre y un registro dañado entre ellos. Respaldo anterior en backup/ver2-2b247bd.

## Ver-2 · revisión 2.3

1. Abre Luz y agua → Revisar interferencias. Se muestran coordenadas locales en centímetros, estancia, planta, gravedad y elementos afectados. Plano y 3D señalan el punto y el volumen implicado. El dosier reproduce los avisos sin los controles de edición.
2. En Cálculos de agua y clima puedes indicar cuánto desciende el falso techo desde la cubierta plana, en cm. Cero lo desactiva. Un cruce con ese plano o con el espacio de una ventana requiere revisión y puede ser intencionado.
3. Probar desvío recalcula una ruta gestionada usando los obstáculos a su altura y el radio de dibujo. Si no encuentra una alternativa libre de obstáculos conserva la ruta anterior. Comprueba los cruces con otras redes y la nueva medición. Puedes deshacer o restablecer todos los desvíos de obstáculos. Las líneas manuales permanecen intactas.
4. Conexiones y duplicados muestra símbolos repetidos, trazados coincidentes, extremos libres y rutas sin continuidad aparente. Compara los enlaces con una tolerancia inferior a 1 cm. No elimina automáticamente tramos compartidos ni equivale a verificar una red completa.
5. Se corrigió la apertura de proyectos con huecos en muros independientes. Si no se puede leer el archivo de proyectos, se intenta conservar una copia local antes de volver a guardar. Descarga los datos anteriores desde el aviso. El archivo de recuperación contiene el conjunto de datos sin reparar. Si falta espacio se bloquea el guardado automático para proteger el original. No se pueden reconstruir datos que ya estuvieran sobrescritos.
6. La geometría usa cajas rectangulares, ejes y diámetros gráficos. Una holgura negativa indica solape estimado y no mide profundidad de penetración dentro del sólido. No comprueba barridos de puertas, todos los encuentros entre plantas, aislamiento ni separación reglamentaria. Los puntos en equipos y los objetos irregulares pueden producir avisos que requieren revisión manual.
7. Se verificaron 51 aserciones unitarias en total, incluidas 7 distancias a cajas. Ejecuta también `python tests/obstaculos.py`. Chromium probó el paso por encima de un equipo, desvío viable e inviable, persistencia, falso techo, muros con huecos, duplicados, descarga de datos dañados y localización 2D y 3D. Respaldo anterior en backup/ver2-24ee72d.

## Ver-2 · revisión 2.2

1. Coloca un cuadro eléctrico y, si corresponde, un subcuadro en Luz y agua. Abre Cuadro y circuitos. Asigna cada toma a una categoría y ramal. Para la alimentación del subcuadro reserva un ramal independiente con origen en el principal.
2. En Asignación al plano edita el nombre y el origen de cada ramal. Para que las rutas automáticas sigan la asignación deben estar aceptadas y disponer de pasos viables. Al borrar el origen asignado se indica que falta y se retira la ruta gestionada. Las líneas manuales siguen requiriendo revisión. No se asignan cargas de forma automática a un subcuadro.
3. En Estimación por ramal indica el tipo de suministro. Asigna L1, L2 o L3 a las cargas monofásicas. La vista suma los vatios declarados, excluye la alimentación del subcuadro para evitar duplicidades y reparte la potencia trifásica a partes iguales. Es una distribución de potencia instalada, sin simultaneidad, cálculo de neutro ni verificación de desequilibrio.
4. Cada hoja de unifilar incluye hasta diez ramales por cuadro. Guarda las hojas por separado en SVG o usa Imprimir / Guardar PDF. Los bloques representan la agrupación declarada. No acreditan conexiones físicas, normalización de símbolos, continuidad del conductor de protección o dimensionamiento de las alimentaciones. El IGA se indica globalmente. La capacidad modular sigue siendo conjunta del proyecto.
5. En Protecciones en presupuesto activa el desglose si la envolvente se valora aparte. Se contabilizan los ID por número y cuadro, los PIA asignados con intensidad indicada y un IGA por cuadro principal cuando se ha indicado su intensidad. Revisa las partidas sin precio y los posibles solapamientos con equipos ya incluidos. Por defecto se conserva el presupuesto anterior.
6. La revisión de [ITC-BT-25, tabla 1](https://www.boe.es/buscar/act.php?id=BOE-A-2002-18099) compara el número de símbolos, la sección declarada y el PIA con referencias de 230 V monofásicos de C1 a C5 y C8 a C11. No se extrapola a otros circuitos. Revisar las excepciones de la tabla y la configuración real, en especial C4. Un símbolo doble se cuenta como un único elemento de dibujo. La ausencia de avisos no implica cumplimiento.
7. Ejecuta `python tests/unifilar.py` desde la carpeta del proyecto. Comprueba asignación, nombres con caracteres especiales, dos cuadros con el mismo número de diferencial, cambio de origen, eliminación, reparto, avisos, dosier y exportaciones. Respaldo de partida en backup/ver2-b7cf0ff.

## Ver-2 · revisión 2.1

- En Instalaciones en la vivienda 3D elige Todas las plantas. Puedes hacer transparente el modelo y cambiar la altura del corte horizontal desde la base. Las plantas se apilan en orden de nivel. La subida definida por el usuario determina la altura entre plantas. Con varias cotas se usa la mayor y se advierte del conflicto. Si no hay subidas, la vista utiliza la mayor altura de estancia sin forjado. No es un levantamiento de cotas reales.
- En Luz y agua → Topología y puertos indica la capacidad del router, switch o panel. Selecciona un origen y un número de puerto por destino. Se muestran duplicados y reservas fuera de capacidad. Selecciona Cat 6 o Cat 6A y acepta las propuestas en Recorridos de la vivienda. Las reservas lógicas no garantizan continuidad de enlace, capacidad de alimentación ni potencia PoE. Los nuevos elementos sin precio llevan una indicación en el presupuesto. Sustituye sus importes antes de utilizar el total.
- En Luz y agua → Cálculos de agua y clima introduce los datos de diseño. El diámetro calculado es teórico. La pérdida de presión supone un conducto de diámetro uniforme, un factor de Darcy y coeficientes locales indicados por el usuario. La presión restante incluye el desnivel. En evacuación se calcula la pendiente media de la proyección horizontal, sin redistribuir cotas. En climatización se estiman renovaciones, sección libre y potencia sensible de calefacción. El dosier recoge hipótesis y resultados. Faltan redes hidráulicas ramificadas, simultaneidad de aparatos, comprobación tramo a tramo, cargas de refrigeración y validación normativa.
- En Luz y agua → Planos SVG, PNG y DXF elige la estancia y la capa. SVG y PNG incluyen leyenda. El lado mayor del PNG mide 4096 píxeles. En DXF R12 importa una unidad como un milímetro. Contiene perímetro, ejes y círculos de ubicación en 2D. No incluye arquitectura completa ni objetos IFC.
- En Presupuesto profesional → Excel XLSX se genera un libro con resumen, partidas, materiales y estancias. Los importes son los del momento de la exportación. Los importes de partidas son previos a imprevistos y descuentos. IVA general inicial del 21 % según la [Agencia Tributaria](https://sede.agenciatributaria.gob.es/Sede/iva/iva-operaciones-inmobiliarias/que-tipo-se-aplica-obras-viviendas/obras-renovacion-reparacion.html). Los valores configurados se respetan. Revisa los tipos por capítulo y los requisitos de cualquier reducción.
- El ejecutable se construye a partir del contenido exacto de Git, sin transformar los finales de línea. La copia de seguridad antes de la revisión 2.1 es backup/ver2-b5f51f2. La PR de continuación es la 7.

## Registro de pruebas

- Esta revisión supera 44 comprobaciones unitarias en total. Ejecuta también `node tests/servicios.cjs` para agua, pendientes y calefacción. Para comprobar los archivos instala `python -m pip install openpyxl ezdxf` y ejecuta `python tests/exportaciones.py`. Se comprobó la lectura de XLSX con openpyxl, auditoría de DXF con ezdxf, análisis XML de SVG, dimensiones de PNG, puertos y duplicados, Cat 6A, cálculos, persistencia e inclusión en el dosier. Chromium de escritorio también pasó las pruebas con dos plantas, transparencia y corte horizontal a 240 cm.


Ejecuta desde la carpeta descomprimida con Node.js 24 y Python 3.12.

- `node tests/cuadro.cjs` pasó 24 comprobaciones de potencias, avisos, modelos antiguos, ramales y estimaciones eléctricas.
- `node tests/geometria.cjs` pasó 11 comprobaciones de A*, desvío mínimo, bloqueo total, tramos paralelos, verticales y a distinta altura.
- `python -m pip install playwright`, después `python -m playwright install chromium` y finalmente `python tests/navegador.py`. Chromium pasó a 1600 × 920 y 390 × 920. Se generan proyectos temporales con tres estancias, dos plantas, un bloqueo, paso y subida. Se comprobaron persistencia, ruta rechazada, retirada del paso, 13 m de cable con margen, dos C4 independientes, recarga sin red con parámetros de URL, bytes PDF, cruces, paralelos, cambio de posición del frigorífico y recuperación de sugerencias. En escritorio se activó WebGL, se cambiaron capas y planta y se editó un punto desde la lista 3D.
- La prueba opera algunos botones por programación. Se variaron dimensiones de pantalla en Chromium de Windows. Faltan pruebas táctiles físicas, impresión visual, rendimiento con proyectos grandes, instalación en otros navegadores y regresión completa. El escenario del frigorífico modifica los datos de entrada y recarga para comprobar la sincronización.

## Límites y continuación

- El buscador combina A* ortogonal dentro de cada estancia con búsqueda de coste mínimo por pasos. Evalúa ejes en planta, sin envolvente del tubo, huecos en muros independientes, pendientes, desniveles complejos ni falsos techos. Los nuevos recorridos pueden compartir origen y volver a elegir el origen viable más cercano al recalcular. Se presupuesta cada recorrido aceptado por separado, con el margen existente del 10 % y precios orientativos. No hay deduplicación de canalizaciones compartidas.
- La escena permite aislar una planta o ver todas a la vez. Las subidas se dibujan desde un extremo de cada cambio de nivel. Hay corte horizontal. La comprobación de estructuras y muebles usa volúmenes aproximados y no incluye proximidad entre estancias. La edición manual pierde la actualización automática de la ruta completa.
- La parte eléctrica sigue siendo orientativa. Faltan la verificación completa de cálculos, el dimensionamiento de las alimentaciones de subcuadros y la simbología normalizada. Las otras instalaciones aún necesitan dimensionamiento y revisión normativa específica.
- Quedan pendientes otras mejoras de arquitectura, realismo, presupuestos, exportaciones, documentación, rendimiento y Windows. El repositorio original contenía HTML, manifest, service worker e iconos. Se añadió el nuevo proyecto de compilación en windows/.
- Próximo paso técnico recomendado: probar la continuidad de rutas parciales y el cambio de origen con dos cuadros, definir cotas absolutas por planta y modelar la envolvente de cada canalización para afinar los avisos de elementos estructurales. Mantener el proyecto de dos plantas como prueba de regresión.

## Respaldo

Antes de Ver-2 se verificó la rama backup/antes-ver-2-1d94b0c en 1d94b0c032ed647e4f83e46546d9a77551868bf8.

Se verificaron backup/antes-de-mejoras en 433ca33bfa5d33320a4933beb8de1676d473a0b5 y backup/instalaciones-20261214-82472cd en 82472cd0661a13b2a97203faa05cdf9dda77d435. Se creó backup/antes-ramales-8c6c24c en 8c6c24cb2384ef0aa485e597fb701b2737ee7672. Git y GitHub confirmaron que la rama de desarrollo ya incluía main al comenzar este lote.


## Lista de control

Pendiente indica que falta implementar o verificar el alcance completo, incluso si ya existía una función parcial.

## 4. Instalación eléctrica inteligente
- [ ] Parcial · Enchufes simples y dobles.
- [ ] Parcial · Enchufes especiales.
- [ ] Pendiente · Interruptores.
- [ ] Parcial · Conmutadores.
- [ ] Parcial · Cruzamientos.
- [ ] Parcial · Pulsadores.
- [ ] Pendiente · Puntos de luz.
- [ ] Parcial · Iluminación LED.
- [ ] Pendiente · Apliques.
- [ ] Parcial · Focos empotrados.
- [ ] Parcial · Iluminación exterior.
- [ ] Parcial · Detectores de presencia.
- [ ] Parcial · Cajas de derivación.
- [ ] Parcial · Tomas de tierra.
- [ ] Pendiente · Cuadros eléctricos.
- [ ] Parcial · Subcuadros.
- [ ] Parcial · Contadores.
- [ ] Pendiente · Alimentación de electrodomésticos.
- [ ] Parcial · Recarga de vehículos eléctricos.
- [ ] Pendiente · Instalaciones fotovoltaicas.
- [ ] Parcial · Baterías.
- [ ] Parcial · Domótica.
- [ ] Parcial · Interruptor general automático.
- [ ] Pendiente · Protección contra sobretensiones.
- [ ] Parcial · Interruptores diferenciales.
- [ ] Parcial · Magnetotérmicos.
- [ ] Parcial · Circuitos independientes.
- [ ] Parcial · Distribución de circuitos entre diferenciales.
- [ ] Parcial · Configuración monofásica y trifásica.
- [ ] Parcial · Potencia prevista.
- [ ] Parcial · Potencia instalada.
- [ ] Parcial · Potencia simultánea estimada.
- [ ] Parcial · Intensidades.
- [ ] Parcial · Secciones de conductores.
- [ ] Pendiente · Longitudes de cable.
- [ ] Parcial · Caída de tensión.
- [ ] Parcial · Capacidad y módulos disponibles del cuadro.
- [ ] Pendiente · Posibilidad de ampliar el cuadro.
- [ ] Parcial · Identificación de cada circuito.
- [ ] Pendiente · Avisos de incompatibilidades y posibles errores.

## 5. Esquema unifilar
- [ ] Pendiente · Alimentación general.
- [ ] Pendiente · Contador.
- [ ] Pendiente · Cuadro eléctrico.
- [ ] Pendiente · Protecciones generales.
- [ ] Parcial · Diferenciales.
- [ ] Parcial · Magnetotérmicos.
- [ ] Pendiente · Circuitos.
- [ ] Parcial · Subcuadros.
- [ ] Pendiente · Identificación de conductores.
- [ ] Parcial · Secciones.
- [ ] Parcial · Intensidades.
- [ ] Pendiente · Potencias.
- [ ] Parcial · Tomas de tierra.
- [ ] Pendiente · Simbología eléctrica normalizada.
- [ ] Pendiente · Leyenda.
- [ ] Pendiente · Numeración automática.
- [ ] Pendiente · Edición manual.
- [ ] Pendiente · Actualización automática al modificar la instalación.
- [ ] Pendiente · Exportación e impresión en PDF.

## 6. Fontanería y saneamiento
- [ ] Parcial · Agua fría.
- [ ] Parcial · Agua caliente sanitaria.
- [ ] Parcial · Retorno de ACS.
- [ ] Parcial · Contadores.
- [ ] Pendiente · Llaves de paso.
- [ ] Pendiente · Colectores.
- [ ] Parcial · Válvulas.
- [ ] Pendiente · Reductores de presión.
- [ ] Pendiente · Termos.
- [ ] Pendiente · Calderas.
- [ ] Pendiente · Aerotermia.
- [ ] Parcial · Acumuladores.
- [ ] Parcial · Bombas.
- [ ] Parcial · Filtros.
- [ ] Parcial · Descalcificadores.
- [ ] Pendiente · Fregaderos.
- [ ] Pendiente · Lavabos.
- [ ] Pendiente · Duchas.
- [ ] Pendiente · Bañeras.
- [ ] Pendiente · Inodoros.
- [ ] Pendiente · Lavadoras.
- [ ] Pendiente · Lavavajillas.
- [ ] Pendiente · Grifos exteriores.
- [ ] Pendiente · Desagües.
- [ ] Pendiente · Sifones.
- [ ] Pendiente · Bajantes.
- [ ] Pendiente · Arquetas.
- [ ] Pendiente · Ventilación de saneamiento.
- [ ] Pendiente · Aguas pluviales.

## 7. Telecomunicaciones y redes
- [ ] Parcial · Tomas RJ45.
- [ ] Parcial · Cableado Cat 6 y Cat 6A.
- [ ] Pendiente · Fibra óptica.
- [ ] Pendiente · Router.
- [ ] Pendiente · ONT.
- [ ] Parcial · Switch.
- [ ] Parcial · Patch panel.
- [ ] Pendiente · Armario rack.
- [ ] Pendiente · Puntos de acceso WiFi.
- [ ] Pendiente · Redes PoE.
- [ ] Pendiente · Tomas de televisión.
- [ ] Pendiente · Antenas.
- [ ] Pendiente · Videoporteros.
- [ ] Parcial · Cámaras de seguridad.
- [ ] Parcial · Alarmas.
- [ ] Pendiente · Sensores.
- [ ] Parcial · Domótica.
- [ ] Pendiente · Canalizaciones de comunicaciones.

## 8. Climatización, calefacción y ventilación
- [ ] Pendiente · Aire acondicionado split.
- [ ] Pendiente · Multisplit.
- [ ] Pendiente · Unidades interiores y exteriores.
- [ ] Pendiente · Aire acondicionado por conductos.
- [ ] Pendiente · Aerotermia.
- [ ] Parcial · Bombas de calor.
- [ ] Pendiente · Calderas.
- [ ] Pendiente · Radiadores.
- [ ] Pendiente · Suelo radiante.
- [ ] Pendiente · Suelo refrescante.
- [ ] Pendiente · Colectores.
- [ ] Pendiente · Termostatos.
- [ ] Pendiente · Zonas térmicas.
- [ ] Pendiente · Conductos.
- [ ] Pendiente · Rejillas.
- [ ] Pendiente · Extractores.
- [ ] Pendiente · Ventilación mecánica.
- [ ] Pendiente · Ventilación de doble flujo.
- [ ] Parcial · Recuperadores de calor.
- [ ] Pendiente · Tuberías frigoríficas.
- [ ] Pendiente · Evacuación de condensados.
- [ ] Pendiente · Aislamiento térmico.

## 9. Recorridos automáticos entre habitaciones y plantas
- [ ] Pendiente · Conectar instalaciones de toda la vivienda.
- [ ] Parcial · Conectar diferentes habitaciones.
- [ ] Parcial · Conectar diferentes plantas.
- [ ] Parcial · Detectar muros.
- [ ] Parcial · Detectar tabiques.
- [ ] Parcial · Detectar puertas y ventanas.
- [ ] Parcial · Detectar pilares y obstáculos.
- [ ] Pendiente · Considerar falsos techos.
- [ ] Pendiente · Considerar patinillos.
- [ ] Pendiente · Considerar pasos de instalaciones.
- [ ] Pendiente · Considerar suelos y forjados.
- [ ] Parcial · Configurar zonas prohibidas de paso.
- [ ] Pendiente · Generar rutas alternativas.
- [ ] Parcial · Optimizar longitudes.
- [ ] Parcial · Evitar obstáculos.
- [ ] Parcial · Editar manualmente cada recorrido.
- [ ] Pendiente · Mantener conexiones mediante identificadores persistentes.
- [ ] Parcial · Actualizar los recorridos al mover o eliminar elementos.
- [ ] Parcial · Conservar los recorridos manuales del usuario.
- [ ] Parcial · Calcular longitudes horizontales y verticales.
- [ ] Parcial · Incorporar los recorridos al presupuesto.

## 10. Instalaciones integradas en 3D
- [ ] Parcial · Electricidad en 3D.
- [ ] Parcial · Fontanería en 3D.
- [ ] Parcial · Saneamiento en 3D.
- [ ] Parcial · Telecomunicaciones en 3D.
- [ ] Parcial · Climatización en 3D.
- [ ] Parcial · Ventilación en 3D.
- [ ] Pendiente · Tuberías con diámetros representados.
- [ ] Parcial · Cables y canalizaciones.
- [ ] Pendiente · Conductos.
- [ ] Parcial · Conexiones verticales.
- [ ] Pendiente · Alturas reales.
- [ ] Parcial · Recorridos entre plantas.
- [ ] Pendiente · Cuadros eléctricos y equipos.
- [ ] Parcial · Colores diferenciados.
- [ ] Parcial · Capas independientes.
- [ ] Parcial · Activación y desactivación de cada instalación.
- [ ] Parcial · Paredes transparentes.
- [ ] Parcial · Ocultación de paredes.
- [ ] Pendiente · Ocultación de techos.
- [ ] Parcial · Vista de sección.
- [ ] Parcial · Vista de corte.
- [ ] Parcial · Rotación.
- [ ] Parcial · Zoom.
- [ ] Pendiente · Desplazamiento.
- [ ] Pendiente · Selección de elementos.
- [ ] Parcial · Visualización de propiedades.
- [ ] Parcial · Edición sincronizada entre 2D y 3D.

## 11. Detección avanzada de interferencias
- [ ] Parcial · Cruces entre cables y tuberías.
- [ ] Parcial · Colisiones entre conductos.
- [ ] Parcial · Interferencias entre instalaciones y estructuras.
- [ ] Parcial · Interferencias con mobiliario.
- [ ] Parcial · Interferencias con puertas y ventanas.
- [ ] Parcial · Interferencias con pilares.
- [ ] Parcial · Interferencias con falsos techos.
- [ ] Parcial · Tramos paralelos demasiado próximos.
- [ ] Pendiente · Colisiones entre elementos considerando sus dimensiones.
- [ ] Parcial · Diferencias de altura.
- [ ] Parcial · Separaciones insuficientes.
- [ ] Pendiente · Tuberías con pendientes incorrectas.
- [ ] Pendiente · Elementos desconectados.
- [ ] Parcial · Recorridos incompletos.
- [ ] Pendiente · Duplicados.
- [ ] Pendiente · Equipos sin alimentación.
- [ ] Pendiente · Aparatos sanitarios sin conexiones necesarias.
- [ ] Pendiente · Tipo de problema.
- [ ] Pendiente · Gravedad.
- [ ] Pendiente · Habitación y planta.
- [ ] Pendiente · Elementos afectados.
- [ ] Pendiente · Coordenadas.
- [ ] Pendiente · Representación visual en 2D y 3D.
- [ ] Pendiente · Posibles soluciones.
- [ ] Pendiente · Opción de corrección automática cuando sea técnicamente viable.

## 12. Diseño arquitectónico y construcción
- [ ] Pendiente · Planos 2D profesionales.
- [ ] Pendiente · Edición precisa de dimensiones.
- [ ] Pendiente · Muros de diferentes espesores.
- [ ] Pendiente · Tabiques.
- [ ] Pendiente · Pilares.
- [ ] Pendiente · Vigas.
- [ ] Pendiente · Puertas y ventanas configurables.
- [ ] Pendiente · Escaleras.
- [ ] Pendiente · Varias plantas.
- [ ] Pendiente · Cubiertas.
- [ ] Pendiente · Terrazas.
- [ ] Pendiente · Garajes.
- [ ] Pendiente · Jardines.
- [ ] Pendiente · Piscinas.
- [ ] Pendiente · Fachadas.
- [ ] Pendiente · Alzados.
- [ ] Parcial · Secciones.
- [ ] Pendiente · Cotas automáticas.
- [ ] Pendiente · Superficies útiles y construidas.
- [ ] Pendiente · Volúmenes.
- [ ] Pendiente · Importación de planos.
- [ ] Pendiente · Escalado de imágenes de referencia.
- [ ] Pendiente · Ajuste a cuadrícula.
- [ ] Pendiente · Alineación inteligente.
- [ ] Pendiente · Detección de colisiones.
- [ ] Pendiente · Medición de distancias.
- [ ] Pendiente · Herramientas de construcción y demolición.

## 13. Realismo visual y diseño interior
- [ ] Pendiente · Materiales realistas.
- [ ] Pendiente · Texturas de alta calidad.
- [ ] Pendiente · Madera.
- [ ] Pendiente · Piedra.
- [ ] Pendiente · Mármol.
- [ ] Pendiente · Cerámica.
- [ ] Pendiente · Parquet.
- [ ] Pendiente · Pintura.
- [ ] Pendiente · Hormigón.
- [ ] Pendiente · Cristal.
- [ ] Pendiente · Metal.
- [ ] Pendiente · Iluminación natural.
- [ ] Pendiente · Iluminación artificial.
- [ ] Pendiente · Sombras.
- [ ] Pendiente · Reflejos.
- [ ] Pendiente · Transparencias.
- [ ] Pendiente · Mobiliario realista.
- [ ] Pendiente · Electrodomésticos.
- [ ] Pendiente · Cocinas completas.
- [ ] Pendiente · Baños completos.
- [ ] Pendiente · Armarios a medida.
- [ ] Pendiente · Muebles personalizados.
- [ ] Parcial · Recorrido virtual en primera persona.
- [ ] Pendiente · Comparación antes y después.
- [ ] Pendiente · Capturas de alta calidad.
- [ ] Pendiente · Vistas realistas de la vivienda.

## 14. Facilidad de uso
- [ ] Pendiente · Organización de herramientas.
- [ ] Pendiente · Menús.
- [ ] Pendiente · Iconos.
- [ ] Pendiente · Paneles laterales.
- [ ] Pendiente · Buscador de funciones.
- [ ] Pendiente · Buscador de mobiliario.
- [ ] Pendiente · Atajos de teclado.
- [ ] Pendiente · Deshacer y rehacer.
- [ ] Pendiente · Selección múltiple.
- [ ] Pendiente · Copiar y pegar.
- [ ] Pendiente · Duplicar.
- [ ] Pendiente · Arrastrar y soltar.
- [ ] Pendiente · Edición numérica precisa.
- [ ] Pendiente · Movimiento con teclado.
- [ ] Pendiente · Guías de alineación.
- [ ] Pendiente · Ayudas contextuales.
- [ ] Pendiente · Tutoriales.
- [ ] Pendiente · Pantalla completa.
- [ ] Pendiente · Diseño adaptable.
- [ ] Pendiente · Guardado automático.
- [ ] Pendiente · Recuperación de proyectos.
- [ ] Pendiente · Historial de versiones.
- [ ] Pendiente · Copias de seguridad de proyectos.

## 15. Presupuestos y materiales
- [ ] Pendiente · Materiales de construcción.
- [ ] Pendiente · Materiales eléctricos.
- [ ] Pendiente · Materiales de fontanería.
- [ ] Pendiente · Materiales de saneamiento.
- [ ] Pendiente · Telecomunicaciones.
- [ ] Pendiente · Climatización.
- [ ] Pendiente · Ventilación.
- [ ] Pendiente · Mobiliario.
- [ ] Pendiente · Electrodomésticos.
- [ ] Pendiente · Revestimientos.
- [ ] Pendiente · Pintura.
- [ ] Pendiente · Mano de obra.
- [ ] Pendiente · Demoliciones.
- [ ] Pendiente · Transporte.
- [ ] Pendiente · Gestión de residuos.
- [ ] Pendiente · Gastos adicionales.
- [ ] Parcial · IVA configurable.
- [ ] Pendiente · Márgenes de desperdicio configurables.
- [ ] Pendiente · Imprevistos.
- [ ] Parcial · Comparación de presupuestos.
- [ ] Parcial · Presupuesto por estancia.
- [ ] Parcial · Presupuesto por planta.
- [ ] Parcial · Presupuesto por oficio.
- [ ] Parcial · Presupuesto general.

## 16. Documentación técnica y exportaciones
- [ ] Pendiente · Portada.
- [ ] Pendiente · Datos del proyecto.
- [ ] Pendiente · Fecha.
- [ ] Pendiente · Índice.
- [ ] Pendiente · Planos generales.
- [ ] Pendiente · Planos por planta.
- [ ] Pendiente · Planos por habitación.
- [ ] Pendiente · Planos acotados.
- [ ] Pendiente · Planos eléctricos.
- [ ] Pendiente · Cuadro eléctrico.
- [ ] Parcial · Esquema unifilar.
- [ ] Pendiente · Planos de fontanería.
- [ ] Pendiente · Planos de saneamiento.
- [ ] Pendiente · Planos de telecomunicaciones.
- [ ] Pendiente · Esquemas de red.
- [ ] Pendiente · Planos de climatización.
- [ ] Pendiente · Planos de ventilación.
- [ ] Pendiente · Vistas 3D.
- [ ] Pendiente · Leyendas.
- [ ] Parcial · Mediciones.
- [ ] Pendiente · Listas de materiales.
- [ ] Parcial · Presupuestos.
- [ ] Parcial · Informes de interferencias.
- [ ] Pendiente · Advertencias técnicas.
- [ ] Pendiente · Referencias normativas.
- [ ] Pendiente · Estado de validación profesional.

## 17. Normativa española
- [ ] Pendiente · REBT.
- [ ] Pendiente · Real Decreto 842/2002.
- [ ] Pendiente · ITC-BT aplicables.
- [ ] Pendiente · CTE.
- [ ] Pendiente · DB-HS.
- [ ] Pendiente · DB-HE.
- [ ] Pendiente · DB-SI.
- [ ] Pendiente · DB-SUA.
- [ ] Pendiente · RITE.
- [ ] Pendiente · Normativa ICT.
- [ ] Pendiente · Otras disposiciones aplicables según el tipo de instalación.

## 18. Arquitectura y mantenimiento
- [ ] Pendiente · Modelo de datos.
- [ ] Pendiente · Interfaz.
- [ ] Pendiente · Motor de dibujo 2D.
- [ ] Pendiente · Motor 3D.
- [ ] Pendiente · Motor de instalaciones.
- [ ] Pendiente · Motor de rutas.
- [ ] Pendiente · Motor de cálculos.
- [ ] Parcial · Motor de interferencias.
- [ ] Parcial · Presupuestos.
- [ ] Parcial · Exportaciones.
- [ ] Pendiente · Persistencia.
- [ ] Pendiente · Pruebas.

## 19. Versión EXE para Windows

## 20. Pruebas obligatorias
- [ ] Pendiente · Creación de viviendas.
- [ ] Pendiente · Creación de habitaciones.
- [ ] Pendiente · Varias plantas.
- [ ] Pendiente · Edición de dimensiones.
- [ ] Pendiente · Colocación de mobiliario.
- [ ] Pendiente · Movimiento de objetos.
- [ ] Parcial · Guardado y apertura de proyectos.
- [ ] Pendiente · Compatibilidad con proyectos antiguos.
- [ ] Pendiente · Deshacer y rehacer.
- [ ] Pendiente · Creación y eliminación de instalaciones.
- [ ] Pendiente · Actualización automática de conexiones.
- [ ] Pendiente · Cuadro eléctrico.
- [ ] Parcial · Esquema unifilar.
- [ ] Parcial · Cálculos eléctricos.
- [ ] Pendiente · Fontanería.
- [ ] Pendiente · Saneamiento.
- [ ] Pendiente · Telecomunicaciones.
- [ ] Pendiente · Climatización.
- [ ] Parcial · Recorridos entre habitaciones.
- [ ] Parcial · Recorridos entre plantas.
- [ ] Pendiente · Instalaciones 3D.
- [ ] Parcial · Detección de interferencias.
- [ ] Parcial · Mediciones.
- [ ] Parcial · Presupuestos.
- [ ] Parcial · Exportaciones.
- [ ] Parcial · Impresión PDF.
- [ ] Parcial · Funcionamiento en PC.
- [ ] Parcial · Funcionamiento en móvil.
- [ ] Pendiente · Rendimiento.
- [ ] Parcial · Funcionamiento sin conexión.
