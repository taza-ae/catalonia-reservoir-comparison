# Més blau al voltant de Sau, més aigua emmagatzemada a Susqueda

**Taza Research · Riu Ter, Catalunya · Gener del 2022 a desembre del 2024**

[Mapa interactiu en anglès](https://taza.ae/research/satellite/ter-reservoirs/) · [36 mesos](../../public/months.csv) · [1.096 dies](../../public/daily.csv) · [Mètode i codi](../../README.md)

Al mapa del juliol del 2024 vam comptar 5.329 píxels classificats com a aigua al voltant de Sau i 4.562 al voltant de Susqueda. Quin dels dos embassaments tenia més aigua?

Segons les dades de l’Agència Catalana de l’Aigua (ACA), Susqueda en tenia més els 31 dies del mes. El volum mitjà va ser de **88,8 hm³ a Susqueda i 59,1 hm³ a Sau**. Un hectòmetre cúbic equival a un milió de metres cúbics.

![Comparació del juliol del 2024 entre els píxels d’aigua de cada finestra i el volum mitjà de cada embassament.](main.png)

## Per què el juliol?

És l’únic mes del calendari amb observacions a totes les cel·les de les dues finestres durant els tres anys. A tots tres mapes del juliol vam comptar més píxels d’aigua al voltant de Sau. Els 93 registres diaris, en canvi, indiquen més volum a Susqueda.

| Juliol | Píxels d’aigua a la finestra de Sau | Píxels d’aigua a la finestra de Susqueda | Volum mitjà a Sau, hm³ | Volum mitjà a Susqueda, hm³ |
| --- | ---: | ---: | ---: | ---: |
| 2022 | 5.869 | 5.518 | 78,92 | 119,67 |
| 2023 | 4.594 | 3.783 | 47,11 | 68,00 |
| 2024 | 5.329 | 4.562 | 59,09 | 88,84 |

El mapa mensual no correspon necessàriament a un sol dia. Per això també vam comparar el dia amb menys volum a Susqueda i el dia amb més volum a Sau dins de cada juliol. Fins i tot així, Susqueda superava Sau en 25,88 hm³ el 2022, en 13,45 hm³ el 2023 i en 13,35 hm³ el 2024.

## Quan falten dades

De les 36 parelles de mapes, sis tenen cobertura completa. En catorze més, les cel·les sense observació no poden canviar l’ordre. Als setze mesos restants no hi ha prou informació per determinar quina finestra tenia més píxels d’aigua.

![Calendari dels 36 mesos amb el nom de la finestra amb més píxels d’aigua quan es pot determinar.](calendar.png)

El volum registrat a Susqueda va superar el de Sau els 1.096 dies. La finestra de Sau va tenir més píxels d’aigua en nou mesos, que sumen 275 dies. La de Susqueda en va tenir més en onze mesos, que sumen 337 dies. Els setze mesos sense resultat clar sumen 484 dies. Cada registre diari es compara amb el mateix mapa que la resta de dies del mes.

## El percentatge també pot canviar l’ordre

El 5 de juliol del 2024 Sau estava al 42,4% de la seva capacitat i Susqueda al 35,8%. En volum, Sau tenia 70,04 hm³ i Susqueda 83,46 hm³. El percentatge depèn de la capacitat de cada embassament.

Les dues finestres fixes fan 480 per 320 cel·les. Poden incloure altres masses d’aigua i deixar fora parts de l’embassament. Els píxels ens parlen de l’aigua en superfície. No indiquen la profunditat ni permeten calcular directament les reserves. La comparació tampoc mesura la precisió del satèl·lit ni estableix una tendència climàtica.

**Gràfics per publicar** · Juliol [PNG](main.png) i [SVG](main.svg) · Calendari [PNG](calendar.png) i [SVG](calendar.svg).

**Crèdits** · [Taza Research](https://taza.ae/research/satellite/ter-reservoirs/), anàlisi, text i disseny [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Conserveu els crèdits i indiqueu els canvis. Les dades d’origen mantenen les seves condicions. [Detall de les fonts](../../NOTICE.md).

Generalitat de Catalunya. Departament de Territori, Habitatge i Transició Ecològica. Agència Catalana de l’Aigua (ACA), [gn9e-3qhr](https://analisi.transparenciacatalunya.cat/Medi-Ambient/Quantitat-d-aigua-als-embassaments-de-les-Conques-/gn9e-3qhr/about_data). Darrera actualització de les dades utilitzades el 28 de desembre del 2026. [Llicència oberta d’ús d’informació – Catalunya](https://web.gencat.cat/ca/generalitat/dades-indicadors/dades-obertes/llicencies).

EC JRC/Google, [Global Surface Water 1.5](https://global-surface-water.appspot.com/download). Landsat imagery courtesy of the U.S. Geological Survey. Contains modified Copernicus data (2022–2024).
