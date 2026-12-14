# Mi Reforma · Seguimiento del 14 de diciembre de 2026

## Entrega parcial de electricidad y persistencia

Se ha comprobado el respaldo original 433ca33bfa5d33320a4933beb8de1676d473a0b5 y creado backup/instalaciones-20261214-82472cd en 82472cd0661a13b2a97203faa05cdf9dda77d435. Rama de trabajo mejoras/instalaciones-profesionales. PR 4 en borrador, con conflictos de fusión detectados al inicio. Sin cambios en main. El HTML probado corresponde al objeto Git ef2463dad9ee293a00aef34f90ba79f3cf3dea5d del commit 35e9ff0. Descartar el commit intermedio 7d40551, que contiene un archivo truncado.

## Instalación y uso

Descomprime el ZIP en una carpeta nueva. Para una prueba rápida abre index.html. Para probar la PWA con Python 3 instalado, abre una terminal en esa carpeta y ejecuta `python -m http.server 8000 --bind 127.0.0.1`. En Edge o Chrome abre http://127.0.0.1:8000/ y espera a que cargue antes de desconectar la red. El almacenamiento es propio de cada dirección y navegador. Exporta una copia JSON de tu proyecto antes de importarlo en esta versión. No contiene el EXE original ni su código de compilación.

1. Abre Plano 2D y entra en Luz y agua. Coloca enchufes y luces en el plano y abre el cuadro de circuitos en el panel de instalaciones.
2. Asigna el uso de cada toma e introduce los vatios totales por punto. Las luces parten de C1. Una toma doble cuenta como un punto. Las potencias vacías quedan pendientes.
3. Introduce los datos que haya determinado el profesional. El número ID identifica un diferencial compartido. Cambia de campo para guardar. El gráfico agrupa las salidas por ese número. La tabla muestra una fila por categoría con puntos. Las entradas sin asignar quedan fuera del dibujo.
4. Usa Imprimir / Guardar PDF. Para corregir datos vuelve a la tabla. El dosier utiliza el mismo resumen.

## Alcance y límites

- Se conservan las categorías y las relaciones de líneas automáticas válidas al leer proyectos. Los extremos de esas líneas siguen las coordenadas del punto al redibujar. Se conservan vértices intermedios dentro de la estancia. No se pueden recuperar identificadores ya borrados por versiones anteriores.
- Se suman los W introducidos sin coeficiente de simultaneidad. No es una previsión de demanda. Se muestran datos incompletos, agrupaciones de más de cinco categorías por ID y C13 compartido. Solo vivienda unifamiliar. Referencia consultada [REBT consolidado, ITC-BT-25, apartado 2.3](https://www.boe.es/buscar/act.php?id=BOE-A-2002-18099). Los avisos son parciales y el gráfico es orientativo. No certifica cumplimiento. No dimensiona ni valida protecciones. Faltan ramales repetidos de una misma categoría, conductores, fases, tierra, contador vinculado, módulos, subcuadros y simbología normalizada.
- El inventario sigue limitado a enchufes simples y dobles, luces de techo y apliques. La configuración es por proyecto. No se han completado la revisión de otras normas, el trazado entre plantas, la geometría 3D ni las restantes secciones. No usar propuestas de recorrido como instrucciones de obra.

## Pruebas reproducibles desde la carpeta del proyecto

- Con Node.js 24 ejecuta `node tests/cuadro.cjs`. Pasaron 8 aserciones de suma, datos incompletos, avisos, proyecto vacío y clasificación anterior.
- Con Python ejecuta `python -m pip install playwright`, `python -m playwright install chromium` y `python tests/navegador.py`. Pasó en Chromium sin interfaz a 1600 × 920 y 390 × 920. Se usó un proyecto de prueba generado a partir del ejemplo inicial, con tres puntos y dos líneas. Se probó edición, aparición y retirada del aviso C13, recarga sin red, conservación de datos y vértices, corrección de un extremo desfasado y generación de bytes PDF. Se abre el cuadro por su control programáticamente. No se ha comprobado la accesibilidad táctil, la maquetación impresa, el arrastre físico ni toda la regresión. Edge se cerró al iniciar la automatización.

## Siguiente intervención

Añadir un identificador estable por ramal independiente de la categoría, migrar asignaciones existentes y comprobar dos C4 con diferenciales distintos al guardar, deshacer, duplicar estancia y exportar. Después modelar pasos autorizados y obstáculos por planta antes de implementar búsqueda A*, derivar geometría común para 3D e interferencias y conectar mediciones. Validar cada etapa con proyectos de varias plantas.

## Lista de control

Pendiente indica que falta implementar o verificar el alcance completo, incluso si ya existía una función parcial.

## 4. Instalación eléctrica inteligente
- [ ] Parcial · Enchufes simples y dobles.
- [ ] Pendiente · Enchufes especiales.
- [ ] Pendiente · Interruptores.
- [ ] Pendiente · Conmutadores.
- [ ] Pendiente · Cruzamientos.
- [ ] Pendiente · Pulsadores.
- [ ] Pendiente · Puntos de luz.
- [ ] Pendiente · Iluminación LED.
- [ ] Pendiente · Apliques.
- [ ] Pendiente · Focos empotrados.
- [ ] Pendiente · Iluminación exterior.
- [ ] Pendiente · Detectores de presencia.
- [ ] Pendiente · Cajas de derivación.
- [ ] Pendiente · Tomas de tierra.
- [ ] Pendiente · Cuadros eléctricos.
- [ ] Pendiente · Subcuadros.
- [ ] Pendiente · Contadores.
- [ ] Pendiente · Alimentación de electrodomésticos.
- [ ] Pendiente · Recarga de vehículos eléctricos.
- [ ] Pendiente · Instalaciones fotovoltaicas.
- [ ] Pendiente · Baterías.
- [ ] Pendiente · Domótica.
- [ ] Parcial · Interruptor general automático.
- [ ] Pendiente · Protección contra sobretensiones.
- [ ] Parcial · Interruptores diferenciales.
- [ ] Parcial · Magnetotérmicos.
- [ ] Pendiente · Circuitos independientes.
- [ ] Parcial · Distribución de circuitos entre diferenciales.
- [ ] Pendiente · Configuración monofásica y trifásica.
- [ ] Pendiente · Potencia prevista.
- [ ] Parcial · Potencia instalada.
- [ ] Pendiente · Potencia simultánea estimada.
- [ ] Pendiente · Intensidades.
- [ ] Parcial · Secciones de conductores.
- [ ] Pendiente · Longitudes de cable.
- [ ] Pendiente · Caída de tensión.
- [ ] Pendiente · Capacidad y módulos disponibles del cuadro.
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
- [ ] Pendiente · Subcuadros.
- [ ] Pendiente · Identificación de conductores.
- [ ] Parcial · Secciones.
- [ ] Pendiente · Intensidades.
- [ ] Pendiente · Potencias.
- [ ] Pendiente · Tomas de tierra.
- [ ] Pendiente · Simbología eléctrica normalizada.
- [ ] Pendiente · Leyenda.
- [ ] Pendiente · Numeración automática.
- [ ] Pendiente · Edición manual.
- [ ] Pendiente · Actualización automática al modificar la instalación.
- [ ] Pendiente · Exportación e impresión en PDF.

## 6. Fontanería y saneamiento
- [ ] Pendiente · Agua fría.
- [ ] Pendiente · Agua caliente sanitaria.
- [ ] Pendiente · Retorno de ACS.
- [ ] Pendiente · Contadores.
- [ ] Pendiente · Llaves de paso.
- [ ] Pendiente · Colectores.
- [ ] Pendiente · Válvulas.
- [ ] Pendiente · Reductores de presión.
- [ ] Pendiente · Termos.
- [ ] Pendiente · Calderas.
- [ ] Pendiente · Aerotermia.
- [ ] Pendiente · Acumuladores.
- [ ] Pendiente · Bombas.
- [ ] Pendiente · Filtros.
- [ ] Pendiente · Descalcificadores.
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
- [ ] Pendiente · Tomas RJ45.
- [ ] Pendiente · Cableado Cat 6 y Cat 6A.
- [ ] Pendiente · Fibra óptica.
- [ ] Pendiente · Router.
- [ ] Pendiente · ONT.
- [ ] Pendiente · Switch.
- [ ] Pendiente · Patch panel.
- [ ] Pendiente · Armario rack.
- [ ] Pendiente · Puntos de acceso WiFi.
- [ ] Pendiente · Redes PoE.
- [ ] Pendiente · Tomas de televisión.
- [ ] Pendiente · Antenas.
- [ ] Pendiente · Videoporteros.
- [ ] Pendiente · Cámaras de seguridad.
- [ ] Pendiente · Alarmas.
- [ ] Pendiente · Sensores.
- [ ] Pendiente · Domótica.
- [ ] Pendiente · Canalizaciones de comunicaciones.

## 8. Climatización, calefacción y ventilación
- [ ] Pendiente · Aire acondicionado split.
- [ ] Pendiente · Multisplit.
- [ ] Pendiente · Unidades interiores y exteriores.
- [ ] Pendiente · Aire acondicionado por conductos.
- [ ] Pendiente · Aerotermia.
- [ ] Pendiente · Bombas de calor.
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
- [ ] Pendiente · Recuperadores de calor.
- [ ] Pendiente · Tuberías frigoríficas.
- [ ] Pendiente · Evacuación de condensados.
- [ ] Pendiente · Aislamiento térmico.

## 9. Recorridos automáticos entre habitaciones y plantas
- [ ] Pendiente · Conectar instalaciones de toda la vivienda.
- [ ] Pendiente · Conectar diferentes habitaciones.
- [ ] Pendiente · Conectar diferentes plantas.
- [ ] Pendiente · Detectar muros.
- [ ] Pendiente · Detectar tabiques.
- [ ] Pendiente · Detectar puertas y ventanas.
- [ ] Pendiente · Detectar pilares y obstáculos.
- [ ] Pendiente · Considerar falsos techos.
- [ ] Pendiente · Considerar patinillos.
- [ ] Pendiente · Considerar pasos de instalaciones.
- [ ] Pendiente · Considerar suelos y forjados.
- [ ] Pendiente · Configurar zonas prohibidas de paso.
- [ ] Pendiente · Generar rutas alternativas.
- [ ] Pendiente · Optimizar longitudes.
- [ ] Pendiente · Evitar obstáculos.
- [ ] Pendiente · Editar manualmente cada recorrido.
- [ ] Pendiente · Mantener conexiones mediante identificadores persistentes.
- [ ] Pendiente · Actualizar los recorridos al mover o eliminar elementos.
- [ ] Pendiente · Conservar los recorridos manuales del usuario.
- [ ] Pendiente · Calcular longitudes horizontales y verticales.
- [ ] Pendiente · Incorporar los recorridos al presupuesto.

## 10. Instalaciones integradas en 3D
- [ ] Pendiente · Electricidad en 3D.
- [ ] Pendiente · Fontanería en 3D.
- [ ] Pendiente · Saneamiento en 3D.
- [ ] Pendiente · Telecomunicaciones en 3D.
- [ ] Pendiente · Climatización en 3D.
- [ ] Pendiente · Ventilación en 3D.
- [ ] Pendiente · Tuberías con diámetros representados.
- [ ] Pendiente · Cables y canalizaciones.
- [ ] Pendiente · Conductos.
- [ ] Pendiente · Conexiones verticales.
- [ ] Pendiente · Alturas reales.
- [ ] Pendiente · Recorridos entre plantas.
- [ ] Pendiente · Cuadros eléctricos y equipos.
- [ ] Pendiente · Colores diferenciados.
- [ ] Pendiente · Capas independientes.
- [ ] Pendiente · Activación y desactivación de cada instalación.
- [ ] Pendiente · Paredes transparentes.
- [ ] Pendiente · Ocultación de paredes.
- [ ] Pendiente · Ocultación de techos.
- [ ] Pendiente · Vista de sección.
- [ ] Pendiente · Vista de corte.
- [ ] Pendiente · Rotación.
- [ ] Pendiente · Zoom.
- [ ] Pendiente · Desplazamiento.
- [ ] Pendiente · Selección de elementos.
- [ ] Pendiente · Visualización de propiedades.
- [ ] Pendiente · Edición sincronizada entre 2D y 3D.

## 11. Detección avanzada de interferencias
- [ ] Pendiente · Cruces entre cables y tuberías.
- [ ] Pendiente · Colisiones entre conductos.
- [ ] Pendiente · Interferencias entre instalaciones y estructuras.
- [ ] Pendiente · Interferencias con mobiliario.
- [ ] Pendiente · Interferencias con puertas y ventanas.
- [ ] Pendiente · Interferencias con pilares.
- [ ] Pendiente · Interferencias con falsos techos.
- [ ] Pendiente · Tramos paralelos demasiado próximos.
- [ ] Pendiente · Colisiones entre elementos considerando sus dimensiones.
- [ ] Pendiente · Diferencias de altura.
- [ ] Pendiente · Separaciones insuficientes.
- [ ] Pendiente · Tuberías con pendientes incorrectas.
- [ ] Pendiente · Elementos desconectados.
- [ ] Pendiente · Recorridos incompletos.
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
- [ ] Pendiente · Recorrido virtual en primera persona.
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
- [ ] Pendiente · IVA configurable.
- [ ] Pendiente · Márgenes de desperdicio configurables.
- [ ] Pendiente · Imprevistos.
- [ ] Pendiente · Comparación de presupuestos.
- [ ] Pendiente · Presupuesto por estancia.
- [ ] Pendiente · Presupuesto por planta.
- [ ] Pendiente · Presupuesto por oficio.
- [ ] Pendiente · Presupuesto general.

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
- [ ] Pendiente · Mediciones.
- [ ] Pendiente · Listas de materiales.
- [ ] Pendiente · Presupuestos.
- [ ] Pendiente · Informes de interferencias.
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
- [ ] Pendiente · Motor de interferencias.
- [ ] Pendiente · Presupuestos.
- [ ] Pendiente · Exportaciones.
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
- [ ] Pendiente · Guardado y apertura de proyectos.
- [ ] Pendiente · Compatibilidad con proyectos antiguos.
- [ ] Pendiente · Deshacer y rehacer.
- [ ] Pendiente · Creación y eliminación de instalaciones.
- [ ] Pendiente · Actualización automática de conexiones.
- [ ] Pendiente · Cuadro eléctrico.
- [ ] Parcial · Esquema unifilar.
- [ ] Pendiente · Cálculos eléctricos.
- [ ] Pendiente · Fontanería.
- [ ] Pendiente · Saneamiento.
- [ ] Pendiente · Telecomunicaciones.
- [ ] Pendiente · Climatización.
- [ ] Pendiente · Recorridos entre habitaciones.
- [ ] Pendiente · Recorridos entre plantas.
- [ ] Pendiente · Instalaciones 3D.
- [ ] Pendiente · Detección de interferencias.
- [ ] Pendiente · Mediciones.
- [ ] Pendiente · Presupuestos.
- [ ] Pendiente · Exportaciones.
- [ ] Parcial · Impresión PDF.
- [ ] Pendiente · Funcionamiento en PC.
- [ ] Pendiente · Funcionamiento en móvil.
- [ ] Pendiente · Rendimiento.
- [ ] Parcial · Funcionamiento sin conexión.
