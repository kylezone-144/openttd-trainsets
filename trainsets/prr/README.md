# Pennsylvania Railroad • Electric Lines

[NewGRF](dist/prr_electric_lines.grf) · [Full package](dist/prr_electric_lines.zip) · [Illustrated field guide](dist/field_guide.html)

[![Tuscan red GG1 No. 4876 at sunset](previews/gg1.png)](previews/)

[High-resolution sprite gallery](previews/) · [Download all 12 PNGs](dist/prr_previews.zip) · [Passenger train formations](previews/trains.png)

An OpenTTD train set covering 1862–1967, from early wooden coaches to the Metroliner trials. The 192 purchase options share 54 depot groups. The historical roster covers 36 locomotives and locomotive variants, 28 powered cars, four electric-service trailers and 120 coaches and associated cars. The fictional Keystone Limited adds four more vehicles.

## Electric profiles · revision 3

[Before and after](dist/electric_profiles.png) · [P5 family comparison](dist/p5_family.png) · [P5b roof detail](dist/p5b_detail.png)

Revised drawings cover all 36 historical locomotive entries, the powered cars and the fictional K-6. The GG1 has higher hoods, inset cab windows and two groups of three drivers. The P5a Modified shares the raised center cab silhouette with a shorter body and a single group of three large drivers. The P5b retains the earlier boxcab, with powered outer trucks, one folded pantograph and one raised.

The four GG1 variants, P5a boxcab, P5a Modified and P5b have dedicated 4× side sprites in fixed and company colours. Other directions use the normal sprite grid. The comparison plates enlarge sprite pixels for inspection.

## Expansion research

[Open the searchable expansion catalog](dist/expansion.html) or browse [the proposed roster, refits and sources](research/README.md). Steam, diesel and freight entries are research for a future expansion. This build carries passengers and mail.

## Play

**Upgrading from revision 2** — Replace `prr_electric_lines.grf` with the new file and rescan NewGRFs. Revision 3 keeps the same `PnE1` identifier and all 192 vehicle IDs. A single copy is enough for new games.

1. Copy `dist/prr_electric_lines.grf` into your OpenTTD NewGRF folder. On Windows the usual location is `Documents\OpenTTD\newgrf`.
2. Open NewGRF Settings, rescan if needed, add **Pennsylvania Railroad - Electric Lines**, then apply the changes before starting a new game. The release was tested with OpenTTD 15.0 on Windows. No track set or other vehicle set is required for the electric era.
3. Start a temperate, sub-arctic or sub-tropical game. Try 1955 for a Tuscan GG1, or 1972 for the complete menu. Powered vehicles use standard electrified rail. Expand the arrows in the depot to find variants. Some starting years can differ from the roster year because OpenTTD schedules vehicle introductions. Vehicles remain available after introduction.
4. The default artwork uses historical colours. Turn on **Use company colours** in the NewGRF parameters for primary company-colour panels with the same glass, detailing and lining. The historical option supports normal zoom 32-bit colour and an indexed fallback. Company colours use indexed sprites.

The earliest powered model in the set is the 1905 AA1. Use a compatible steam locomotive from another set if you want to run wooden coaches in the nineteenth century. The two-body electrics fit into one purchase. Both third-rail and overhead equipment work on standard electrified track. The artwork distinguishes them. Some passenger and baggage combines carry passengers only. Dedicated baggage, mail and generator cars use mail. Purchase motors and trailers separately.

## Suggested trains

| Starting point | Formation from the front | Capacity |
| --- | --- | ---: |
| 1913 | DD1, four original P70s | 352 passengers |
| 1935 | Two MP54E3 and MP54T pairs | 288 passengers |
| 1955 | Tuscan GG1, two P85H coaches, PP85 parlor, POC85B observation | 179 passengers |
| 1955 | K-6 Broadwing, Meridian chair car, vista dome and observation lounge | 148 passengers |
| 1960 | Broad-stripe GG1, HP53, seven P85K tubular coaches | 574 passengers and 20 bags of mail |
| 1972 | MP85E4, MPC85E5, MPB85E5, MP85E4 | 246 passengers |

These formations illustrate game combinations. The set leaves historical operating restrictions, permanent couplings, minimum train lengths and power-car requirements to the player. Observation cars show a finished rear when last in the consist. Electric cars have separate leading, intermediate and trailing views.

## Keystone Limited

![The four Keystone variants in an illustrated viaduct scene](dist/keystone_limited.png)

For a new game, enable only **Pennsylvania Railroad - Electric Lines**. The original Keystone Limited prototype used its own ID, KSL1. Keep that file available for old saves that require it. The combined release retains the PRR ID PnE1 and its existing vehicle IDs.

| Model | Expand in the depot | Game year | Role |
| --- | --- | ---: | --- |
| K-6 Broadwing Electric | GG1 | 1947 | 4,620 hp at 100 mph |
| Meridian Chair Car | P85 | 1948 | 64 seats |
| Meridian Vista Dome | P85 | 1950 | 48 seats |
| Meridian Observation Lounge | POC70 | 1949 | 36 seats |

Place the lounge last for its rounded rear and marker lights. It uses a through vestibule when another car follows. The four vehicles default to Brunswick green. Enable **Tuscan red for the Keystone Limited** for the alternate paint. **Use company colours** takes priority over both fixed liveries. See [both paint schemes and the eight views](dist/keystone_roster.png).

### In-game screenshots

These OpenTTD screenshots show the original standalone prototype with OpenGFX, before the vehicles were folded into the PRR set.

[Bend](screenshots/bend.png) · [Curve](screenshots/curve1.png) · [Crest](screenshots/crest.png) · [Descent](screenshots/drop.png) · [Hill](screenshots/hill1.png)

## Explore

- [Field guide](dist/field_guide.html) opens offline in a browser. Filter by year and vehicle type or search by class, vehicle name or ID. Open an entry for all directions and references.
- [Full vehicle index](dist/vehicle_index.png) shows every purchase profile. [Selected trains](dist/lineup.png) shows example formations made with those sprites.
- [Roster](dist/roster.csv) lists game properties, known road numbers or examples, and the source keys explained in [Sources](SOURCES.md). The first matching art ID identifies identical sets of eight purchase views. There are 181 distinct sets. Five additional Silverliner III series, five Pullman plans and one combine reuse existing exteriors.
- [1954 register mapping](dist/register_1954.csv) connects the coach and MU sections and selected parlor entries to purchase IDs. The 1954 checklist is the firmest point of comparison. No all-time car-by-car inventory is claimed. Early wooden stock, obscure conversions and industrial equipment include estimates.

## Rebuild and test

The ZIP includes the [shared pixel grid](../../shared/art.py), [normal electric drawings](electrics.py) and [extra zoom sides](gg1.py). From the repository or extracted ZIP root, with Python 3.11 or newer, run these commands in order.

```text
python -m pip install -r requirements.txt
python trainsets/prr/build.py
python trainsets/prr/profiles.py
python trainsets/prr/gallery.py
python trainsets/prr/lineup.py
python trainsets/prr/keystone.py
python trainsets/prr/guide.py
python trainsets/prr/research/catalog.py
node trainsets/prr/test/guide.cjs
node trainsets/prr/test/catalog.cjs
python trainsets/prr/test_game.py
python trainsets/prr/package.py
```

The guide test uses Node.js. The build uses only Python, Pillow and NML. The illustrated plates use Georgia and Arial on Windows and have DejaVu fallbacks. Edit `fleet.txt` for roster data, `numbers.txt` for recorded numbers, `register.txt` for the checklist and `draw.py` for the native sprite drawings. Generated NML, language and graphic files are included.

The optional game test expects OpenTTD for Windows and an OpenGFX tar. Set the environment variables `OPENTTD_DIR` and `OPENGFX_TAR` if the defaults in `test_game.py` differ. A temporary copy of OpenTTD, separate configuration, map and test AI run inside `trainsets/prr/.test-game`. The test checks availability, purchases, engine power, nonzero capacities and sales. It couples and moves the GG1 and MP54 examples, then runs the Keystone formation with each of its three paint settings. It uses flat track and a headless video driver.
