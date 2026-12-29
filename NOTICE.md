# Provider credits and scope of reuse

Taza Research (2026). [Satellite water labels and recorded storage at Sau and Susqueda, Catalonia, 2022–2024](https://taza.ae/research/satellite/ter-reservoirs/). Version 1.0.0.

**Suggested credit for a figure**

> [Taza Research](https://taza.ae/research/satellite/ter-reservoirs/). Analysis and design [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). EC JRC/Google, Global Surface Water 1.5. Landsat imagery courtesy of the U.S. Geological Survey. Contains modified Copernicus data (2022–2024). Generalitat de Catalunya. Departament de Territori, Habitatge i Transició Ecològica. Agència Catalana de l’Aigua (ACA), gn9e-3qhr. Updated 28 December 2026. Source data retain their own terms, including the [Catalan open information licence](https://web.gencat.cat/ca/generalitat/dades-indicadors/dades-obertes/llicencies).

Keep the source notices and state any changes to the figures or calculations. The Taza name identifies the publisher. No provider endorsement is implied.

## Underlying satellite classifications

Source: EC JRC/Google, [Global Surface Water v1.5, Monthly History](https://global-surface-water.appspot.com/download). Landsat imagery courtesy of the U.S. Geological Survey. Contains modified Copernicus data (2022–2024). The original classifications retain their Copernicus terms. See the [download documentation](https://global-surface-water.appspot.com/gsw/Download_Instructions.html).

Method reference: Pekel, Jean-François, Andrew Cottam, Noel Gorelick and Alan S. Belward (2016). [High-resolution mapping of global surface water and its long-term changes](https://doi.org/10.1038/nature20584). *Nature* 540, 418–422. This paper describes the underlying method. See the [tile manifest](src/tiles.csv) for the actual data edition, files and observation months.

Taza extracted two rectangles from tile 0° E, 50° N. The original values are unchanged. Taza compressed the classifications, counted water and unobserved pixels, calculated strict bounds and assigned the publication colours. Taza’s graphic design and analysis are separate from the original satellite material.

The two binary streams store maps in chronological order, north to south and west to east, without padding. Each unsigned LEB128 integer encodes four times the run length plus the class. Values 0, 1 and 2 mean unobserved, other and water respectively. Each month has 153,600 cells. The hashes in [tiles.csv](src/tiles.csv) are SHA-256 digests of **uncompressed windows** as unsigned bytes. They do not cover the full 40,000 by 40,000 GeoTIFF. The [input manifest](INPUTS.sha256) covers the shipped files.

## Storage and percentage full

Generalitat de Catalunya. Departament de Territori, Habitatge i Transició Ecològica. Agència Catalana de l’Aigua (ACA).

[Quantitat d’aigua als embassaments de les Conques Internes de Catalunya (dades diàries)](https://analisi.transparenciacatalunya.cat/Medi-Ambient/Quantitat-d-aigua-als-embassaments-de-les-Conques-/gn9e-3qhr/about_data), gn9e-3qhr. Last data update for this extract 28 December 2026 at 11:00:05 UTC. Retrieved 29 December 2026. [Provider metadata](https://analisi.transparenciacatalunya.cat/api/views/gn9e-3qhr) · [Query and field descriptions](src/aca.json).

The [Llicència oberta d’ús d’informació – Catalunya](https://web.gencat.cat/ca/generalitat/dades-indicadors/dades-obertes/llicencies) governs the provider’s information. Obtain reuse rights from the source. Taza does not sublicense those records. Cite the provider and update date, retain the original notices, keep the information intact and preserve its meaning. The provider’s logos and marks are outside the grant. Refer to the linked licence for the full conditions.

Taza selected dates and four fields for Sau and Susqueda. The archived [CSV response](src/aca.csv) is unchanged. The same historical volumes and percentages appear in the offline daily inspector. Taza calculated monthly means, orders and differences and matched daily dates to their corresponding monthly map. The original volume field reports the volume associated with a measured water level. It is separate from the satellite classifications. A later official revision can differ from this dated snapshot.

## Geographic checks

We checked place names against the [Institut Cartogràfic i Geològic de Catalunya topographic service](https://www.icgc.cat/ca/Geoinformacio-i-mapes/Geoinformacio-en-linia-Geoserveis/WMS-Topografics/WMS-Mapa-topografic-1250000) and the [ACA reservoir catalogue](https://aplicacions.aca.gencat.cat/sdim2/apirest/catalog?componentType=embassament). No topographic image is republished. The catalogue gives these reference positions for the two volume stations.

| Station | Sensor | Latitude | Longitude |
| --- | --- | ---: | ---: |
| Embassament de Sau (Ter) | CALC000145 | 41.968624956 | 2.413554059 |
| Embassament de Susqueda (Ter) | CALC000158 | 41.979075237 | 2.527357457 |

These points confirm that the [windows](src/windows.csv) contain the named stations. They cannot establish reservoir boundaries. The [ACA monitoring service](https://aca.gencat.cat/ca/laigua/consulta-de-dades/dades-obertes/dades-obertes-temps-real) describes the catalogue. No present-day capacity has been applied to the historical percentages.

See [LICENSE](LICENSE) for component terms. Source records and underlying classifications are excluded from the CC BY and MIT grants for original Taza work.
