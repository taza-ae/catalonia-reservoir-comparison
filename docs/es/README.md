# Más azul alrededor de Sau, más agua almacenada en Susqueda

**Taza Research · Río Ter, Cataluña · Enero de 2022 a diciembre de 2024**

[Mapa interactivo en inglés](https://taza.ae/research/satellite/ter-reservoirs/) · [36 meses](../../public/months.csv) · [1.096 días](../../public/daily.csv) · [Método y código](../../README.md)

En el mapa de julio de 2024 contamos 5.329 píxeles clasificados como agua alrededor de Sau y 4.562 alrededor de Susqueda. ¿Qué embalse tenía más agua?

Según los registros de la Agencia Catalana del Agua (ACA), Susqueda almacenó más agua los 31 días del mes. El volumen medio fue de **88,8 hm³ en Susqueda y 59,1 hm³ en Sau**. Un hectómetro cúbico equivale a un millón de metros cúbicos.

![Comparación de julio de 2024 entre los píxeles de agua de cada ventana y el volumen medio de cada embalse.](main.png)

## Por qué elegimos julio

Fue el único mes del calendario con observaciones en todas las celdas de ambas ventanas en los tres años. En los tres mapas de julio había más píxeles de agua alrededor de Sau. Los 93 registros diarios, en cambio, indican un mayor volumen en Susqueda.

| Julio | Píxeles de agua en la ventana de Sau | Píxeles de agua en la ventana de Susqueda | Volumen medio en Sau, hm³ | Volumen medio en Susqueda, hm³ |
| --- | ---: | ---: | ---: | ---: |
| 2022 | 5.869 | 5.518 | 78,92 | 119,67 |
| 2023 | 4.594 | 3.783 | 47,11 | 68,00 |
| 2024 | 5.329 | 4.562 | 59,09 | 88,84 |

El mapa mensual no corresponde necesariamente a un solo día. Por eso también comparamos el día de menor volumen en Susqueda con el de mayor volumen en Sau dentro de cada julio. Incluso así, Susqueda superaba a Sau en 25,88 hm³ en 2022, 13,45 hm³ en 2023 y 13,35 hm³ en 2024.

## Qué hacemos cuando faltan observaciones

De los 36 pares de mapas, seis tienen cobertura completa. En otros catorce, las celdas sin observación no pueden cambiar el orden. En los dieciséis meses restantes faltan datos para determinar qué ventana tenía más píxeles de agua.

![Calendario de los 36 meses con el nombre de la ventana que tenía más píxeles de agua cuando se puede determinar.](calendar.png)

El volumen registrado en Susqueda superó al de Sau los 1.096 días. La ventana de Sau tuvo más píxeles de agua en nueve meses, que suman 275 días. La de Susqueda tuvo más en once meses, que suman 337 días. Los dieciséis meses sin un resultado claro suman 484 días. A todos los registros diarios de un mismo mes les corresponde un solo mapa.

## El porcentaje también puede cambiar el orden

El 5 de julio de 2024 Sau estaba al 42,4% de su capacidad y Susqueda al 35,8%. Sin embargo, Sau almacenaba 70,04 hm³ y Susqueda 83,46 hm³. El porcentaje se calcula sobre la capacidad de cada embalse.

Cada ventana fija contiene 480 por 320 celdas. Puede incluir otras masas de agua y dejar fuera partes del embalse. Los píxeles indican la presencia de agua en superficie. No miden la profundidad ni permiten calcular directamente las reservas. La comparación tampoco mide la precisión del satélite ni establece una tendencia climática.

**Gráficos para publicar** · Julio [PNG](main.png) y [SVG](main.svg) · Calendario [PNG](calendar.png) y [SVG](calendar.svg).

**Créditos** · [Taza Research](https://taza.ae/research/satellite/ter-reservoirs/), análisis, texto y diseño [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Mantenga los créditos e indique los cambios. Los datos de origen conservan sus propias condiciones. [Detalle de las fuentes](../../NOTICE.md).

Generalitat de Catalunya. Departament de Territori, Habitatge i Transició Ecològica. Agència Catalana de l’Aigua (ACA), [gn9e-3qhr](https://analisi.transparenciacatalunya.cat/Medi-Ambient/Quantitat-d-aigua-als-embassaments-de-les-Conques-/gn9e-3qhr/about_data). Última actualización de los datos utilizados el 28 de diciembre de 2026. [Llicència oberta d’ús d’informació – Catalunya](https://web.gencat.cat/ca/generalitat/dades-indicadors/dades-obertes/llicencies).

EC JRC/Google, [Global Surface Water 1.5](https://global-surface-water.appspot.com/download). Landsat imagery courtesy of the U.S. Geological Survey. Contains modified Copernicus data (2022–2024).
