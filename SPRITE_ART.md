# Drawing OpenTTD trains at normal zoom

Start with the smallest view that has to sell the design. A player watching a train round a bend should still recognise it when the long side disappears. Give the vehicle one distinctive shape, one recognisable pattern of light and dark, and one colour accent that survives the turn.

## What the source art teaches

These are measurements from the first vehicle row of each linked source sheet. The dimensions cover the visible pixels in the east-facing view, including any projections. Transparent padding is excluded. They describe these examples only.

| Vehicle | Side view | What to carry into an original design |
| --- | ---: | --- |
| JP+ [orange low-cab commuter](https://github.com/OpenTTD-JPplus/JPplusMU/blob/master/gfx/JNR/emu101_103/Orange/101-1-1.png) | 32 × 12 | Repeated dark window groups break up a broad field of paint. Leave some paint uninterrupted so the colour reads at speed. |
| JP+ [485](https://github.com/OpenTTD-JPplus/JPplusMU/blob/master/gfx/JNR/emu485_489/JNR/485-1-1.png) | 32 × 13 | The raised cab and projecting nose give the silhouette a direction. The cream and red bands make the same shape easy to follow on the diagonal. |
| JP+ [E233](https://github.com/OpenTTD-JPplus/JPplusMU/blob/master/gfx/JRE/emuE233/E233-0_v2_32bpp.png) | 32 × 12 | A narrow orange stripe holds the silver cars together. A dark cab face gives tiny lamps enough contrast to signal direction. |
| Iron Horse [Gronk](https://github.com/andythenorth/iron-horse/blob/main/src/graphics/pony/gronk.png) | 17 × 12 | On a short shunter, keep the cab tall and let the step down to the hood do most of the work. |
| Iron Horse [Stag](https://github.com/andythenorth/iron-horse/blob/main/src/graphics/pony/stag.png) | 25 × 12 | The spacing between chimney, dome and cab makes the steam profile readable. Preserve those gaps. |
| Iron Horse [Phoenix](https://github.com/andythenorth/iron-horse/blob/main/src/graphics/pony/phoenix.png) and [Resilient](https://github.com/andythenorth/iron-horse/blob/main/src/graphics/pony/resilient.png) | 33 × 12 each | Compare the ends. A few pixels of setback between nose and roof can distinguish two diesels of equal size. |

### Where a few pixels matter

- **Lamp contrast.** Compare the [E233 front and back rows](https://github.com/OpenTTD-JPplus/JPplusMU/blob/master/src/JRE/EMU/E233_series.pnml) with the cabs facing the viewer. Of 188 visible pixels, only two change, from pale yellow to red. Keep the surrounding glass quiet enough for that change to register.
- **Recolouring.** In Resilient's first east-facing view, 147 of 368 visible pixels use the primary company-colour range. Those pixels span seven shades. The paint itself describes the brighter shoulder and darker sill. The running gear stays independent of the player's colour.

## Drawing sequence

1. **Choose the identifying features.** Pick a profile cue, a cue visible head-on and a roof detail visible from behind. For a multiple unit, sketch the whole formation so the door spacing, stripe, car ends and pantographs have a deliberate rhythm.
2. **Block in three views.** Draw the side, cab face and one approaching diagonal together. Establish the rail contact, couplers, roof, window belt and bogie centres. For a conventional full-length vehicle, try a 32-pixel side span with about 12 pixels of visible height. Keep the family height when shortening a vehicle. Re-space its equipment.
3. **Test in greyscale.** Start with the roof, body, glazing and underframe as distinct masses. A useful first pass for a 12-pixel passenger car gives four rows to the roof and its shoulder, seven to the body including two for glass, and one to the deepest running-gear shadow. Adjust for the prototype. A locomotive may need two rows for its wheels and tanks.
4. **Light the surfaces.** Use the [classic high light from screen lower right](https://wiki.openttd.org/en/Development/NewGRF/Recommended%20Standards#Graphics_guidelines). Put a narrow highlight along a curved roof's lit shoulder, a shadow under its lip and the deepest darks in recesses. Re-light mirrored geometry. Keep the light fixed as the vehicle turns.
5. **Redraw the diagonals.** Step long edges two pixels across for each pixel up or down. Place the cab, doors and bogies by their relative positions along the vehicle. Merge adjacent panes when space runs out. Keep the stripe at the same level on the body as it wraps around the nose. Check both diagonals at 1×.
6. **Spend detail where it earns its place.** Build [connected pixel clusters](https://pixeljoint.com/forum/forum_posts.asp?TID=11299). Group vents into a shaded panel, pick out a few wheel rims and reserve isolated bright pixels for lamps or metal glints. Remove any mark that makes the body look speckled in a line of cars.

## Sheet and game checks

- Use [screen directions](https://github.com/OpenTTD/OpenTTD/blob/master/src/direction_type.h) in clockwise order from north for a full [eight-view spriteset](https://newgrf-specs.tt-wiki.net/wiki/NML:Spriteset). Check the side carrying any asymmetric fittings and the end carrying the lights.
- Match the drawing to its [alignment template](https://wiki.openttd.org/en/Development/NewGRF/Alignment). The [JP+ standard template](https://github.com/OpenTTD-JPplus/JPplusMU/blob/master/src/template.pnml) uses 8 × 24, 22 × 20 and 32 × 17 cells for end, diagonal and side views. [Iron Horse](https://github.com/andythenorth/iron-horse/blob/main/src/global_constants.py) uses 8 × 29, 26 × 24 and 33 × 16, with offsets by vehicle length. Keep cell dimensions, offsets and vehicle spacing separate.
- For indexed art, preserve the [DOS palette](https://newgrf-specs.tt-wiki.net/wiki/PalettesAndCoordinates). Use index 0 for transparency and 15 for near-white. Avoid accidental animation colours. Reserve [indices 198–205](https://github.com/andythenorth/iron-horse/blob/main/src/polar_fox/constants.py) for the primary company colour and 80–87 for the secondary when enabled. For 32bpp art, keep the same pixel discipline and use a [remap mask](https://newgrf-specs.tt-wiki.net/wiki/RealSprites) if needed.
- Inspect at 1× first, then enlarge with nearest-neighbour sampling to fix stray pixels. Compare against grass, ballast and snow. Try dark and pale company colours. Check the purchase image separately.
- In game, run a coupled pair and a longer train through curves, slopes and reversals. Watch the couplers for gaps, the wheel line for jumps, the roof for clipping and the cab for wrong-end lights. Recheck at normal speed after every offset change.
