# Tūranga, Christchurch | Aerial comparison, 2016 and 2023

**A new roof is visible at the public library site.** In the 2016 aerial photographs, the area immediately southeast of the Colombo and Gloucester Street intersection shows exposed ground and a fence line. In 2023 a long grey roof occupies that area. A blue-green panel with repeated diagonal framing is visible within the roof. Its eastern roof edge is in the adjoining tile.

## Independent project record

[Christchurch City Libraries](https://my.christchurchcitylibraries.com/turanga/turanga-about-the-building/) identifies Tūranga at 60 Cathedral Square, Christchurch. The [library chronology](https://my.christchurchcitylibraries.com/factsheet/) records groundworks starting on 22 February 2016, the first foundation pour on 26 October 2016 and public opening on 12 October 2018. A [government briefing, page 7](https://www.dpmc.govt.nz/sites/default/files/2019-09/Briefing-to-Incoming-Associate-Minister-for-Greater-Christchurch-Regeneration.pdf#page=7) reports completion in 2018. The opening date is a separate milestone from contractual acceptance.

## How to check the pixels

Open each year's two original RGB GeoTIFFs together in a GIS. Use NZTM2000 (EPSG:2193) and zoom to **E 1,570,615–1,570,740, N 5,180,220–5,180,280**. Toggle the years at the same scale. Gloucester Street runs along the north and Colombo Street lies to the west. The [library location](https://my.christchurchcitylibraries.com/locations/central/) is near 172.63716° E, 43.53005° S.

| Capture window in UTC | West tile BX24_500_028028 | East tile BX24_500_028029 |
|---|---|---|
| 21 Jan 11:00 to 19 Feb 11:00, 2016 | [STAC item][w16] · [GeoTIFF][tw16] | [STAC item][e16] · [GeoTIFF][te16] |
| 15 Jan 11:00 to 4 Apr 12:00, 2023 | [STAC item][w23] · [GeoTIFF][tw23] | [STAC item][e23] · [GeoTIFF][te23] |

For a direct visual check, use the **west tile** at full resolution, columns 2650–2989 and rows 220–504. The 2016 fence crosses exposed ground here. In 2023 the blue-green panel fills much of this window. In the **east tile**, columns 0–154 and rows 115–649 show the change from open ground to the roof edge. Indices start at zero at the upper left.

Both years have the same 3,200 × 4,800 grid per tile at 0.075 m per pixel. The west and east origins are E 1,570,480 and E 1,570,720 respectively, both at N 5,180,280. I inspected embedded overviews and the full-resolution windows, and verified each original file against its STAC checksum. The capture windows come from the items' start and end times. The precise day each part of the site was photographed is unknown.

**Scope.** The change is consistent with the documented build. These views cannot establish the precise date of construction, contracted quantities, workmanship, acceptance, payments, value for money or misconduct. Shadows and building displacement can affect apparent edges.

## Image credits

[LINZ public imagery catalogue](https://nz-imagery.s3.ap-southeast-2.amazonaws.com/catalog.json), checked 20 December 2026. Toitū Te Whenua Land Information New Zealand hosts and processes both collections under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [2015–2016 collection][c16] licensed by Christchurch City Council, produced by AAM NZ. [2023 collection][c23] licensed by Environment Canterbury, produced by Landpro. All links lead to the original data.

[c16]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2015-2016_0.075m/rgb/2193/collection.json
[w16]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2015-2016_0.075m/rgb/2193/BX24_500_028028.json
[tw16]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2015-2016_0.075m/rgb/2193/BX24_500_028028.tiff
[e16]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2015-2016_0.075m/rgb/2193/BX24_500_028029.json
[te16]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2015-2016_0.075m/rgb/2193/BX24_500_028029.tiff
[c23]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2023_0.075m/rgb/2193/collection.json
[w23]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2023_0.075m/rgb/2193/BX24_500_028028.json
[tw23]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2023_0.075m/rgb/2193/BX24_500_028028.tiff
[e23]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2023_0.075m/rgb/2193/BX24_500_028029.json
[te23]: https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2023_0.075m/rgb/2193/BX24_500_028029.tiff
