### [PR #509](https://github.com/thecolab-ai/.skills/pull/509) · A local positive control for Dunedin

Keep the Christchurch surveys at Dunedin as a negative control. Add the local surveys against the same station box. This catches a case where the first result misses the centre of the site.

I ran [`34154bed06e37dbc24d3a156597bb6af7e1444bc`](https://github.com/thecolab-ai/.skills/tree/34154bed06e37dbc24d3a156597bb6af7e1444bc/skills/nz-stac) on Python 3.14.7. The upstream contract test passed 55 fixture assertions with no live checks. Separately, I replayed four complete LINZ Collection documents and eight candidate Items through `cli.main()`, replacing only `fetch_json` with local reads. I used the [upstream boxes](https://github.com/thecolab-ai/.skills/blob/34154bed06e37dbc24d3a156597bb6af7e1444bc/skills/nz-stac/scripts/smoke_test.py) and `--limit 5`.

| Site | RGB surveys | Items inspected per survey | Pairs |
|---|---|---|---|
| Cathedral Square | Christchurch 2015–16 and 2023 | 2, 2 | 1 · BX24_500_028028 |
| Dunedin Railway Station | Same Christchurch surveys | 0, 0 | 0 |
| Dunedin Railway Station | Dunedin 2013 and 2018–19 | 2, 2 | 2 · CE17_1000_3022 and CE17_1000_3023 |

```sh
python3 skills/nz-stac/scripts/cli.py pairs \
  imagery:otago/dunedin_2013_0.125m/rgb/2193 \
  imagery:otago/dunedin_2018-2019_0.1m/rgb/2193 \
  --bbox 170.5072,-45.8756,170.5090,-45.8746 --limit 5 --json
```

With `--limit 1`, `matched=2` and `truncated=true`. The single returned western polygon occupied only 10.98% of the rectangle in longitude/latitude space. The eastern polygon contained the centre and covered the other 89.02%. I checked the split independently against the straight shared edge. Reversing the surveys in GeoJSON mode preserved both areas and chronology. Check truncation before combining polygons and count the station once.

All six matching Items repeat their survey windows. The later Dunedin window spans 13 January 2018 to 6 April 2019 UTC. These metadata alone cannot date an exposure, verify usable pixels, measure work or establish completion or payment. No rasters were fetched.

[Code](https://github.com/thecolab-ai/.skills/blob/34154bed06e37dbc24d3a156597bb6af7e1444bc/LICENSE) © 2026 TheColabAI contributors, MIT. Survey metadata via Toitū Te Whenua LINZ, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Licensors are [Christchurch City Council](https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2015-2016_0.075m/rgb/2193/collection.json), [Environment Canterbury](https://nz-imagery.s3.ap-southeast-2.amazonaws.com/canterbury/christchurch_2023_0.075m/rgb/2193/collection.json) and Dunedin City Council ([2013](https://nz-imagery.s3.ap-southeast-2.amazonaws.com/otago/dunedin_2013_0.125m/rgb/2193/collection.json), [2018–19](https://nz-imagery.s3.ap-southeast-2.amazonaws.com/otago/dunedin_2018-2019_0.1m/rgb/2193/collection.json)). Percentages are my calculations.
