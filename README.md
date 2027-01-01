# OpenTTD Trainsets

This collection keeps each trainset in its own folder under [trainsets](trainsets), with a playable NewGRF, original pixel art, build scripts and tests.

| Trainset | Equipment | Downloads |
| --- | --- | --- |
| [Pennsylvania Railroad · Electric Lines](trainsets/prr) | 188 PRR options and four fictional Keystone Limited vehicles | [GRF](trainsets/prr/dist/prr_electric_lines.grf) · [Complete ZIP](trainsets/prr/dist/prr_electric_lines.zip) |

Open the GRF link and choose **Download raw file** on GitHub. Put the file in your OpenTTD `newgrf` folder, usually `Documents\OpenTTD\newgrf` on Windows. Add the set in **NewGRF Settings** before starting a game. The PRR set uses standard electrified rail.

## Pennsylvania Railroad

[![Tuscan red GG1 No. 4876 at sunset](trainsets/prr/previews/gg1.png)](trainsets/prr/previews/)

[High-resolution gallery](trainsets/prr/previews/) · [All 36 electric locomotives](trainsets/prr/previews/electrics.png) · [Passenger trains](trainsets/prr/previews/trains.png) · [Download the 12 PNGs](trainsets/prr/dist/prr_previews.zip)

Start in 1955 for a Tuscan red GG1 with Congressional coaches, or 1972 to see the entire fleet. The [illustrated index](trainsets/prr/dist/vehicle_index.png) shows every purchase option. Download the [offline field guide](trainsets/prr/dist/field_guide.html) to search by class and compare all eight directions.

[Roster](trainsets/prr/dist/roster.csv) · [1954 register](trainsets/prr/dist/register_1954.csv) · [Historical sources](trainsets/prr/SOURCES.md) · [Build and play guide](trainsets/prr/README.md)

[Expansion research](trainsets/prr/research/) covers steam, diesel and freight equipment for FIRS. The current playable release carries passengers and mail.

The [Keystone Limited](trainsets/prr/README.md#keystone-limited) is included in the PRR NewGRF. Search the depot for **K-6** and **Meridian** to find the four fictional vehicles. The historical Keystone tubular train has its own P85K coaches and HP53 power car.

## Working on a set

Install the shared dependencies with `python -m pip install -r requirements.txt`. Run the commands in each trainset's README from the repository root. The [pixel drawing code](shared/art.py) and [sprite design notes](SPRITE_ART.md) are available for future sets.

For a new set, add a folder under `trainsets/` with a unique GRFID and its own README, artwork, tests and `dist/` files. Add a row to the table above so players can find it.
