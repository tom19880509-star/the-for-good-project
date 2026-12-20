# What the imagery footprints cover

Both imagery collections covered the centre and full window at 1,680 of 1,828 sample locations. The remaining 148 Auckland centres fell outside the common footprint. No centre passed while its window failed.

| Sample and imagery collections | Locations | Centre covered in both | Window covered in both | Window contains full mapped feature or group | Both window coverage and full containment |
|---|---:|---:|---:|---:|---:|
| Auckland Transport roads, 2017 and 2024 | 1,673 | 1,525 | 1,525 | 205 | 200 |
| Christchurch City Council pipe codes, 2015–16 and 2023 | 155 | 155 | 155 | 0 | 0 |

All Auckland points lay strictly inside the corresponding polygons. All Christchurch points were within 0.00000001° of the selected centreline, allowing for rounding. No window enclosed its whole selected pipe or any of the 2,041 sampled pipe features assigned to their respective windows. A code can cover many dispersed assets.

We checked 3,207 cached LINZ STAC item geometries with Shapely 2.1.2, independently of the pairing software. For each WGS84 window extending 0.00015° in each direction, we took the union of intersecting footprints per collection and intersected the two unions. Tests included boundary points. We separately checked whether the window contained all parts of the mapped road polygon or all sampled lines for the code.

This tests cached metadata. It cannot establish catalogue completeness, usable pixels, construction timing, completion, payment or misconduct. The mapped features may differ from the work area. Buried pipes may be invisible in aerial photos.

Derived from [Auckland Transport PublicProjects](https://www.arcgis.com/home/item.html?id=2ba102832e8b4d69a15e33e9a1c8d63a), LINZ aerial imagery metadata and Christchurch City Council OpenData [Sw Pipe](https://www.arcgis.com/home/item.html?id=5cd829411a5b4473a8185374f8d9f6dc), [Ww Pipe](https://www.arcgis.com/home/item.html?id=947779d80ef143098d25dbd04e291eb0) and [Ws Pipe](https://www.arcgis.com/home/item.html?id=89b0ae1d890448bda00d417cb4c3c9d3) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Council records were filtered and grouped, and representative points were derived from the mapped features.
