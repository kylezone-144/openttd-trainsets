# Pennsylvania Railroad · Expansion research

[Search the catalog offline](../dist/expansion.html) · [Steam](steam.csv) · [Diesel](diesel.csv) · [Freight](freight.csv) · [FIRS cargoes](firs.csv) · [Refit profiles](profiles.csv)

These are candidates for expanding Electric Lines. The playable GRF still has 192 purchase options and carries passengers and mail. Every proposed role, priority, load graphic and cargo assignment below is a design decision. A source establishes the equipment or cargo, without implying that the PRR handled every suggested commodity in that car.

## What to build first

| Service | First equipment to draw | Why it earns a place |
| --- | --- | --- |
| Early passenger and freight | D1, G1, H1, H3, D16sb, H6 | Use the wooden coaches already in the set. The ten-wheeler can handle mixed trains between the lighter American and the freight Consolidation. |
| Branch and commuter | B6sb, H10s, G5s, E6s | Shunting, local freight, frequent P70 stops and short express trains need different acceleration. |
| Main line steam | K4s, L1s, I1sa, M1a, J1 | Pair Pacific and Mikado silhouettes. Give the Decapod a low-speed advantage and the Mountain higher freight speed. |
| First diesels | SW, VO-1000, E7, F3, F7, RF-16, GP7, RS-3 | One short switcher, a passenger cab, freight cab and booster combinations, then hood units. Reserve the Sharknose for a distinctly Pennsy profile. |
| Steel district | C1, RT-624, Train Master, GP9, C628, SD40 | A transfer engine can link yard and mill while road power handles the mountain crossing. Keep the E44 relevant on electrified routes. |
| Passenger transition | E8A, BP20, PA-1, FP7A | Contrast streamlined passenger diesels with the GG1 under wire. Allow P85 cars on either side of an engine change. |
| Optional showpieces | CC2s, Q1, Q2, S1, S2, T1, Centipede, Aerotrain | Separate rigid duplexes, articulated machinery and demonstrators. Check long bodies on bends before selecting lengths. |

The steam file has **146 research entries**, including 56 marked **Check**. It groups build batches, rebuilds and class families, with individual numbers for exceptional engines. A row with multiple classes can share graphics. One locomotive may appear both as an original and a rebuild. The early class index includes acquired lines and unverified diagrams. The list is incomplete for early named engines, industrial locomotives, lease history and subclass changes. The diesel file has **71 candidate groups** and two excluded orders. Keep the C636 and U33C out of PRR operation because deliveries went to Penn Central [PC]. A booster is a distinct body even when grouped with its A unit.

**Dates** in steam are build ranges for the cited batches, example engines or diagram years. The date of a preserved engine can precede its final subclass. Diesel years generally follow the model cross-reference [D], with the repower dated from [DS]. Confirm individual arrivals, booster availability and conversions before assigning game introduction dates. The SW1 and DRS dates in particular need reconciliation. Check diagrams for horsepower, weight, tractive effort, axle loads and tender dimensions before balance work.

**Tier 1** gives a useful first roster. **Tier 2** expands eras and services. **Tier 3** adds rarities and variations. **Check** needs further verification, and **Exclude** records a boundary case.

## Freight and FIRS

The 193 entries in [freight.csv](freight.csv) start with all 140 class or group rows from the October 1, 1954 interchange snapshot [W]. These rows reconcile to **183,689 cars**. Blank counts have no part in that sum. The other 53 entries cover earlier and later fleets, equipment variants, pooled cars and game proposals. They include deliberately overlapping variants such as the F30D piggyback conversion. A date beginning with “by” is a documented sighting, often in a top-classes table. Lengths are approximate values from the class notes. They can denote interior or nominal length.

| 1954 category | Cars | What should stand out at normal zoom |
| --- | ---: | --- |
| Hoppers | 71,756 | H21A group and short GLa together account for 61,248. Use different bay counts and noticeably different lengths. |
| Boxcars | 66,099 | Start with the 23,083 X29s. Add a rounded X31A roof, then the longer X38 with auto-parts doors. |
| Gondolas | 41,726 | Contrast the G22, the 52 ft 6 in G31A and long 65 ft 6 in G26. Change what projects above the sides. |
| Flats | 2,767 | Start with F30A. Add the striking FD1 depressed deck for machinery and F39 for road trailers. |
| Stock | 1,320 | K7A before K8. Alternate dark gaps and light slats. |
| Coke | 21 | Rare coke racks make a mill train distinctive. Keep ordinary coal hoppers available for coke. |

### A playable sequence

1. **Temperate Basic** has 18 labels in FIRS 5.2.0 [E]. The existing passenger and mail cars cover two. Try a GLa or H21A for the open loads, G22 for scrap and steel, X29 for packaged goods and supplies, R7 or FGE for chilled goods and milk, K7A for livestock. Allow drums of chemicals in a suitable industrial boxcar. Use a clean body for food service.
2. **Steeltown** has 62 labels. Bring coal to the coke ovens, limestone to the works and ore to the blast furnaces. Give ore in ordinary hoppers two small piles over the trucks [O]. Switch to G38 and G39 ore cars around 1960. Keep the long gondola for pipe and shapes, a short one for scrap and a covered one for finished strip. Model loaded plate, bundled bar and wire rod as distinct pixel patterns.
3. **Special traffic** fills the remaining gaps. UTLX, FGE, GPEX and TTX liveries identify interchange or pooled equipment. Use separate tanks for crude, acids, food liquids and pressure service. A private tank or cylinder rack in the proposals is a period interpretation. Verify drawings before giving it a road number. Cassava and diamonds are gameplay accommodations for other economies.
4. **Implementation** should define a cargo translation table using the exact four-character labels in [firs.csv](firs.csv). Preserve all underscores. Restrict refits for each actual car after selecting a profile. The broad box profile covers many possible variants, including clean, packaged and industrial traffic. Split them in the depot. Keep specialized loads distinct and assign empty, partial and full images. Use cargo classes as a fallback for unknown industry sets [F].

[profiles.csv](profiles.csv) links each drawing concept to candidate labels. [firs.csv](firs.csv) gives the reverse lookup, a first example and the five economies in which to test. The proposed tier 1 profiles plus current passenger and mail cars cover all 96 labels on paper across eras. One economy activates a subset. Test purchases, refits, station acceptance, cargo sprites and unloading in each economy after implementation. No FIRS gameplay test is claimed here.

## Sources

The letters below are the keys in the expansion files. The electric register has its own [source key](../SOURCES.md).

- **S** [American-Rails · PRR steam construction and retirement batches](https://www.american-rails.com/prrstm1906.html)
- **R** [Railroad Museum of Pennsylvania · collection records](https://www.rrmuseumpa.org/our-trains)
- **C** [PRR classification index and constituent lines](https://en.wikipedia.org/wiki/Pennsylvania_Railroad_locomotive_classification)
- **M** [Railroad Museum yard · M1b No. 6755 and rebuilds](https://www.rgusrail.com/parmpyard.html)
- **L** [Locobase · 4-4-0](https://www.steamlocomotive.com/locobase.php?country=USA&railroad=prr&wheel=4-4-0) · [4-6-0](https://www.steamlocomotive.com/locobase.php?country=USA&railroad=prr&wheel=4-6-0) · [2-8-0](https://www.steamlocomotive.com/locobase.php?country=USA&railroad=prr&wheel=2-8-0) · [4-4-2](https://www.steamlocomotive.com/locobase.php?country=USA&railroad=prr&wheel=4-4-2) · [2-6-0](https://www.steamlocomotive.com/locobase.php?country=USA&railroad=prr&wheel=2-6-0) · [0-4-0](https://www.steamlocomotive.com/locobase.php?country=USA&railroad=prr&wheel=0-4-0)
- **D** [Jerry Britton · diesel classes, models and PRR years](https://jbritton.pennsyrr.com/index.php/tpm/106-diesel-locomotive-class-model-cross-reference)
- **DS** [The Diesel Shop · numbers, production batches and conversions](https://www.thedieselshop.us/PRR.HTML)
- **A** [Altoona Works · diesel and electric roster](https://www.altoonaworks.info/rosters/prr-electric-diesel.pdf)
- **PC** [Diesel Era · C636 and U33C transition](https://dieselera.com/penn-central-alco-c-636-and-ge-u33c/)
- **W** [The Pennsy Modeler · October 1954 interchange roster from the January 1955 ORER](https://jbritton.pennsyrr.com/index.php/tpm/248-1954-freight-class-model-cross-reference)
- **T** [The Pennsy Modeler · freight fleet snapshots, 1927–1967](https://jbritton.pennsyrr.com/index.php/tpm/blogs/latest-articles-blog/733-makeup-of-the-freight-car-fleet-over-time)
- **O** [Iron ore loading and hopper selection](https://jbritton.pennsyrr.com/index.php/tpm/98-iron-ore-traffic-on-the-prr)
- **NR** [National Register museum inventory · GL hopper](https://npgallery.nps.gov/GetAsset/d0f57fa3-31f0-4722-91ee-ec185ff9306f#page=15)
- **P** [TrucTrain and Trailer Train flatcars](https://jbritton.pennsyrr.com/index.php/tpm/601-tructrain-trailers-2)
- **X** [Conrail Historical Society · X58 class](https://conrailarchive.thecrhs.org/browse/equipment-type/freight-cars-and-equipment/boxcars/50-boxcars/class-x58-and-subclasses)
- **I** [R7 refrigerator cars and lease history](https://jbritton.pennsyrr.com/index.php/tpm/blogs/latest-articles-blog/1055-r7-series-reefer-information-for-modelers)
- **J** [Fruit Growers Express interchange](https://jbritton.pennsyrr.com/index.php/tpm/interchange/interchange-series-2/82-interchange-fruit-growers-express)
- **G** [Illinois Railway Museum · GPEX 1021](https://www.irm.org/player/gpex1021/)
- **U** [Union Tank Car Company classes and special uses](https://jbritton.pennsyrr.com/index.php/other-stuff/union-tank-car-co-utlx)
- **F** [FIRS 5.2.0 · cargo labels and classes](https://grf.farm/firs/5.2.0/html/code_reference.html)
- **E** [FIRS 5.2.0 · economy membership](https://grf.farm/firs/5.2.0/html/economies.html)

For drawings, use the [Pennsylvania State Archives tracing index](https://www.pa.gov/agencies/phmc/pa-state-archives/research-online/research-guides/prr-locomotive-and-car-drawings) and [locomotive classification chart](https://www.pa.gov/content/dam/copapwp-pagov/en/phmc/documents/archives/research-online/documents/m286prrlococlasschart.pdf).
