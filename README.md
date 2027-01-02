# More blue around Sau in July, more water stored at Susqueda

**Taza Research · Catalonia, Spain · January 2022 to December 2024**

[Explore the monthly maps](https://taza.ae/research/satellite/ter-reservoirs/) · [36 months](public/months.csv) · [1,096 dates](public/daily.csv) · [Català](docs/ca/README.md) · [Español](docs/es/README.md)

Which reservoir held more water? In July 2024 the satellite map around Sau had **5,329 water pixels**. Downstream on the River Ter, the map around Susqueda had **4,562**. Yet Susqueda held about **50% more water** on average that month.

Advance the map to August. Susqueda now has 4,750 water pixels against Sau’s 4,133. The order on the map changes. The order in the storage records stays the same.

![In July 2024 the window around Sau has 767 more water cells, while Susqueda averages 88.8 million cubic metres of stored water against Sau’s 59.1 million.](public/main.png)

## Why July?

It was the only calendar month in this three-year release with every cell observed in both of our windows in all three years. We selected this pair of reservoirs for the contrast between surface labels and storage. We publish the full 36 months, including maps with no observations, so that readers can test other choices.

| July | Sau window, water pixels | Susqueda window, water pixels | Sau mean, hm³ | Susqueda mean, hm³ | Lowest Susqueda volume minus highest Sau volume, hm³ |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2022 | 5,869 | 5,518 | 78.92 | 119.67 | 25.88 |
| 2023 | 4,594 | 3,783 | 47.11 | 68.00 | 13.45 |
| 2024 | 5,329 | 4,562 | 59.09 | 88.84 | 13.35 |

One cubic hectometre (hm³) is one million cubic metres. The last column addresses a timing problem. A monthly satellite product does not give us a single observation date to match to the daily volume record. In **each July**, even the lowest Susqueda reading exceeded the highest Sau reading. Any pairing of dates within that July would put Susqueda ahead on volume.

The windows around Sau had more cells marked as water on all three July maps. Susqueda had more recorded storage on **all 93 July dates**. Satellite water labels describe the surface. They say nothing directly about depth.

## See all 36 months

The Catalan Water Agency (ACA) reported a higher volume for Susqueda in all **1,096** daily comparisons. The smallest lead was 1.75 hm³ on 21 June 2024. The map counts give a more varied picture.

| Higher water count in these windows | Fully observed months | Partial months with a clear order | Months with unresolved order | Daily records in those months |
| --- | ---: | ---: | ---: | ---: |
| Sau | 5 | 4 | 0 | 275 |
| Susqueda | 1 | 10 | 0 | 337 |
| Unclear | 0 | 0 | 16 | 484 |

Each date shares the same map as every other date in that month. The daily totals describe how many storage comparisons fall into each group of months. They provide no measure of satellite accuracy. Using only fully observed maps leaves five months with different orders and one with the same order, covering 154 and 31 dates respectively.

![Calendar showing which of the two windows had more water cells in each month. Nine favour Sau, eleven favour Susqueda and sixteen have too many unobserved cells to rank.](public/calendar.png)

### How much can a missing cell change?

In August 2022 Sau had 5,652 observed water cells and Susqueda 5,533. If 120 of the 556 unobserved Susqueda cells were water, the order would reverse. We leave the answer open.

In April 2022 Sau had 6,874 water cells. Susqueda had 6,236 and 138 missing cells. Even if all 138 were water, Susqueda would reach only 6,374.

For each map we use the observed water count as the lower bound and add all unobserved cells for the upper bound. We name a leader only when the lower bound for one window **strictly exceeds** the upper bound for the other. These bounds address missing labels only. Misclassification and the choice of rectangle can still affect the answer.

### Which was fuller?

On 5 July 2024, Sau was **42.4% full** and Susqueda **35.8% full**. Yet the recorded volumes were 70.04 and 83.46 hm³ respectively. Each percentage uses the capacity of its own reservoir. We take these historical percentages directly from ACA. Applying current capacity figures to earlier readings could change them.

Sau had the higher percentage on 126 dates. Susqueda led on 969. The remaining date was a tie at the agency’s published precision. In the [interactive](https://taza.ae/research/satellite/ter-reservoirs/), expand the daily comparison and slide between dates. Only the daily records change.

## What exactly is on each map?

We selected two non-overlapping rectangles on the original 0.00025° grid, each with 480 columns and 320 rows. Each rectangle includes its corresponding ACA volume station. We checked the names against Catalonia’s [topographic map](https://geoserveis.icgc.cat/servei/catalunya/topografia-250000/wms?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetMap&LAYERS=topografia-250000&STYLES=&FORMAT=image/png&SRS=EPSG:4326&BBOX=2.25,41.90,2.63,42.06&WIDTH=980&HEIGHT=550) and [station catalogue](https://aplicacions.aca.gencat.cat/sdim2/apirest/catalog?componentType=embassament).

| Study window | Longitude, °E | Latitude, °N | ACA volume sensor | Daily station label |
| --- | --- | --- | --- | --- |
| Sau | 2.300 to 2.420 | 41.950 to 42.030 | CALC000145 | Embassament de Sau (Vilanova de Sau) |
| Susqueda | 2.425 to 2.545 | 41.935 to 42.015 | CALC000158 | Embassament de Susqueda (Osor) |

The windows include any neighbouring water and can omit parts of the reservoir. They have the same number of cells but slightly different areas on the ground. In the publication maps the horizontal scale accounts for the central latitude. The figures show a map classification in a fixed window. They cannot establish exact reservoir area, depth, usable water, water supply, climate trends or the causes of changes.

### What survives a different way of counting?

We tested each of the six fully observed months in eleven ways, including the full count. [All 66 results](docs/checks.csv) are available.

* Restrict the count to the largest connected patch. Test shared edges only, then shared edges or corners.
* Trim 10, 20 or 30 cells from each side of each window.
* Remove one or two layers of edge cells, or grow the water labels by one or two layers. Each step uses the four adjacent cells and treats the outside as dry.
* Weight each water cell by the cosine of its centre latitude to account approximately for different ground areas. These are weighted counts.

All variants preserve the order in the three July comparisons. **August 2023 is sensitive to connectivity.** With shared edges only, the largest water patch around Sau has 3,517 cells and the one around Susqueda 3,565. Allow shared corners and the counts become 3,918 and 3,565. The main comparison always counts all observed water labels. These checks cannot establish that a different window or another reservoir would give the same result.

## Work with the data

| File | Contents |
| --- | --- |
| [months.csv](public/months.csv) | 36 records, one per month. Counts, missing cells, bounds, means and daily comparisons. |
| [daily.csv](public/daily.csv) | 1,096 records, one per date. Signed differences in volume and percentage full, and the monthly map order. |
| [checks.csv](docs/checks.csv) | 66 sensitivity checks restricted to fully observed months. |
| [Station observations](src/aca.csv) | 2,192 official daily observations as returned by the [archived query](src/aca.json). Source terms apply. |
| [Satellite manifest](src/tiles.csv) | Original tile URLs and checksums of the two uncompressed row-major windows in each month. |
| [Window coordinates](src/windows.csv) | Zero-based row and column offsets, geographic bounds and sizes. |

In the monthly file, multiply a window’s observed count by 100 and divide by 153,600 for its coverage percentage. An observed water count of zero with zero observed cells means **no observation**. The upper bound is then 153,600. Both windows are wholly unobserved in ten months.

* `coverage` is `complete` for full coverage, `bounded` for a strict order despite missing observations and `uncertain` when no order can be established.
* `monthly_map_leader` is the window with the higher water count under the bounds test, or `unknown`. `mean_storage_leader` compares the arithmetic means of all dates in that month.
* `minimum_gap_hm3` and `maximum_gap_hm3` refer to the smallest and largest **same-date** differences, Susqueda minus Sau, in the month. They differ from the cross-date comparison in the July table above.
* In the daily file, `susqueda_minus_sau_hm3` is Susqueda minus Sau in million cubic metres. `sau_minus_susqueda_pp` is Sau minus Susqueda in percentage points. `percentage_leader` compares the reported percentages. A `tie` reflects the published precision.
* `comparison` compares the monthly water count order with the day’s storage order. The possible values are `same`, `different` and `unknown`. Group rows by `month` to join the two files. Source credit and update fields accompany the measurements.

### Verify a number without installing a package

Download the release and open [public/index.html](public/index.html) in a browser for the complete offline tool. In Python, this example reads the two tables using only the standard library.

```python
import csv
from collections import Counter

with open("public/months.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["month"].endswith("-07"):
            print(row["month"], row["sau_water"], row["susqueda_water"])

with open("public/daily.csv", newline="", encoding="utf-8") as f:
    print(Counter(r["comparison"] for r in csv.DictReader(f)))
```

The pixel reader prints all 36 labels at a chosen position. Rows start at zero from the north and columns at zero from the west.

```sh
python read_pixel.py sau 102 161
python read_pixel.py susqueda 102 366
python check.py
```

[check.py](check.py) verifies every window against the uncompressed digests and independently recomputes the calendar, all daily comparisons and all eleven variants per complete month with no external Python packages.

### Rebuild the release

Verify the original package before rebuilding. The offline build uses Python 3.9.6, NumPy 2.0.2 and SciPy 1.13.1. Use a fresh environment.

```sh
shasum -a 256 -c SHA256SUMS
python -m pip install -r requirements.txt
python build.py
python check.py
```

The Python build writes all CSVs, the standalone page, editorial JSON and the six SVG graphics. Render the PNGs and test the browser with Node.js and Playwright. The reference build used Node.js 26.13.1 and Playwright 1.62.1. Set `BROWSER_BIN` to a local Chromium binary if needed. Fonts and browser versions can affect the rendered PNGs.

```sh
npm install --no-save --package-lock=false playwright@1.62.1
npx playwright install chromium
node render.cjs
node qa.cjs
```

The default build works offline after dependency installation. To check the published source tiles, install Rasterio and either provide the 36 original files or use the optional web mode. The latter requests only the header and two compressed image blocks per month from the original archive. It checks all 72 uncompressed window hashes and reproduces both classification streams.

```sh
python -m pip install -r requirements-extract.txt
python extract.py --tiles /path/to/original/tiles extracted
```

For the network option use `python extract.py --web extracted` instead of the local tile command. The [exact ACA query](src/aca.json) is also recorded. The agency may revise its live series after the release.

### Graphics for publication

| Language | July comparison | Calendar |
| --- | --- | --- |
| English | [PNG](public/main.png) · [SVG](public/main.svg) | [PNG](public/calendar.png) · [SVG](public/calendar.svg) |
| [Català](docs/ca/README.md) | [PNG](docs/ca/main.png) · [SVG](docs/ca/main.svg) | [PNG](docs/ca/calendar.png) · [SVG](docs/ca/calendar.svg) |
| [Español](docs/es/README.md) | [PNG](docs/es/main.png) · [SVG](docs/es/main.svg) | [PNG](docs/es/calendar.png) · [SVG](docs/es/calendar.svg) |

Credit [Taza Research (taza.ae)](https://taza.ae/research/satellite/ter-reservoirs/). Taza’s original analysis, editorial text and graphic design use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Keep provider credits and identify changes. Code under MIT. See [NOTICE.md](NOTICE.md), [LICENSE](LICENSE) and [CITATION.cff](CITATION.cff).

**Satellite source** · EC JRC/Google, [Global Surface Water v1.5](https://global-surface-water.appspot.com/download). Landsat imagery courtesy of the U.S. Geological Survey. Contains modified Copernicus data (2022–2024). Source data retain the original terms.

**Storage source** · Generalitat de Catalunya. Departament de Territori, Habitatge i Transició Ecològica. Agència Catalana de l’Aigua (ACA), [gn9e-3qhr](https://analisi.transparenciacatalunya.cat/Medi-Ambient/Quantitat-d-aigua-als-embassaments-de-les-Conques-/gn9e-3qhr/about_data). Updated 28 December 2026. The [Catalan open information licence](https://web.gencat.cat/ca/generalitat/dades-indicadors/dades-obertes/llicencies) governs those source records. Taza does not sublicense them.
