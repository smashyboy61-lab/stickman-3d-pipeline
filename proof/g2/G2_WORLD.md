# G2 — World / Set List (5 named sets)

All sets are real 3D scenes built from stick-it v4 primitives and groups (`scripts/g2_kit.py`, `scripts/g2_set1.py` … `g2_set5.py` → `projects/g2/sets/s1..s5.json`). Look: chunky, readable stylized fantasy — stone walls, towers, banners, torches, gates, rubble, smoke, dramatic skies. **No modern skyline, no streetlamp, no blue neon ring, no tech-demo leftovers.**
Review plate (1080x1920, final lighting, no text): `proof/g2/sets/set{1..5}_*.png`.

## S1 — Ashen Gate at Dawn  (hook, shot 1)
| | |
|---|---|
| Palette | cold dawn blue `#5a6ea8` sky, slate stone `#4a4d5e`, warm gold window light `#ffb45a`, crimson banners `#9e1c22` |
| Time of day | First light; low sun from screen-left, long purple shadows |
| Key light | Warm directional key from left-front (`#ffd2a0`) + cool sky fill + gold rim spot behind the wall; 3 emissive window bands |
| Fog / atmosphere | Light distance fog (blue), low drifting ambient motes, flat cloud bands on the horizon |
| Hero props | Ruined gatehouse with broken arch + portcullis, two cracked towers, hero's broken-wall perch (beveled block), torn hanging banners, rubble piles, three small floating golden kingdoms in the sky |
| Depth layers | FG: rubble heap + perch block; MG: gate wall, banners, hero; BG: skyline of ruined towers on two hill bands + floating kingdoms + sky clouds |

## S2 — Broken Crown Courtyard at Dusk  (shots 2, 3, 4)
| | |
|---|---|
| Palette | dusk plum `#3a2b4a` sky, warm cobble `#b98a5e`, dark brick `#3c2c32`, gold windows `#ffbf66`, crimson banners |
| Time of day | Late dusk; sun low from camera-left, sky purple |
| Key light | Warm key `#ffb878` from front-left on the hero, cool violet fill, orange window glow rims; one shaft on the stairs |
| Fog / atmosphere | Thin violet fog, floating dust motes in the key light |
| Hero props | Broken stairway with collapsed column, headless king statue on a plinth, leaning pillar, torn banner poles, tipped cart/barrel shapes, rubble blocks, stone fountain stump |
| Depth layers | FG: broken columns/rubble at frame bottom; MG: hero, stairs, banners, wall with glowing windows; BG: tall tower blocks, broken keep silhouette, sky + moon sliver |

## S3 — King Aldric's Golden Terrace  (shots 5, 6, 12)
| | |
|---|---|
| Palette | royal gold `#d6a02e`, purple velvet `#5a2a86`, cream marble `#e8dcc8`, crimson carpet `#a81c28`, teal-night horizon |
| Time of day | Golden hour → early night for shot 12 (same set, sky cooled for the over-shoulder insert) |
| Key light | Big warm gold key from high right on the throne, purple bounce from the canopy, gold rim strip on the balustrade; teal fill from the open terrace side |
| Fog / atmosphere | Warm haze behind the columns, light purple distance fog, golden motes |
| Hero props | Throne with tall purple velvet canopy and gold frame, round golden dais with ring trim, gold balustrade, treasure piles (coins, goblets, chest), two gold braziers, purple banners, cypress columns, palace facade with gold arched windows |
| Depth layers | FG: dais + carpet + brazier (and the rival's crown/cape in shot 12); MG: throne, canopy, treasure, two guards; BG: palace towers and arches, dark hills, the distant colossus fortress with teal windows (shot 12 only), sky |

## S4 — Rune Forge Yard at Night (storm)  (shots 7, 8, 9, 10, 11)
| | |
|---|---|
| Palette | midnight navy `#0c1430`, storm blue `#1d2c55`, rune cyan `#4fd8ff`, forge gold `#ffc76a`, brick `#2c2434`, crimson guards |
| Time of day | Night; storm clouds and rain, moonlight from behind |
| Key light | Cool moon key from behind-right (rim on helmets and shoulders), cyan point light at the hero's feet (`#4fd8ff`), warm gold points at the rune ring and two obelisk braziers, warm build light on the tower, brief orange blast light at the impact |
| Fog / atmosphere | Heavy blue fog, fast storm sky, floating embers and motes, glowing rune seams under the blocks |
| Hero props | Rune circle: concentric emissive rings + 16 rune slabs on the ground, 8 rune obelisks around the yard, half-built stone tower with levitating blocks and cyan glow strips, wooden hoarding wall + gate, brick pillars, 2 braziers, crimson banner |
| Depth layers | FG: rune rings + hero (and guards in shots 10–11); MG: obelisks, floating blocks, tower build, hoarding wall; BG: distant wall + towers, storm sky with clouds, drifting block silhouettes |

## S5 — Restored Citadel at Dawn  (shots 13–17 + end-card plate)
| | |
|---|---|
| Palette | dawn rose `#b48aa8` stone, gold roof trim `#d9a441`, crimson carpet `#9e1c28`, teal spectral `#6ed6d8`, storm navy `#1e2a55`, warm windows `#ffd27a` |
| Time of day | Dawn under a breaking storm: warm rising light on the citadel, dark vortex still overhead |
| Key light | Warm low key from camera-right (`#ffc890`) on the facade and hero, teal bounce/fill around the ghost, gold window glow, cool storm rim on tower tops; brief orange blast light at 28.12 s |
| Fog / atmosphere | Pink-teal distance fog, storm vortex (ring of dark cloud spheres + torus rings) with lightning flashes, glowing motes around the ghost, drifting smoke from the hit tower |
| Hero props | Keep with big round rose window and gold frame, 4 gold-roofed corner towers with banners, crimson carpet + white dais with gold ring, 12 halberdiers in two rows, 8 braziers, 8 crimson-banner poles, gate wall with towers, storm vortex |
| Depth layers | FG: dais, carpet, hero, guard rows, braziers; MG: keep, rose window, corner towers, ghost (2.35× scale); BG: storm vortex, cloud floor, lightning, far hills |

## Engine notes for these sets
- Scenery group primitives: `beveled_box`, `box`, `cylinder`, `torus` (rotated x 90° to lie flat), `poly`, `emissive` strips; terrain + horizon hills; PBR procedural mapping (≈200 mapped materials per set: procedural, normal, roughness, AO).
- Lighting per set: 1 directional key + 1 hemisphere/fill + 2–4 point/spot practical lights (kept ≤5 dynamic lights per set for capture speed).
- Explosion: `explosion_3d` radius ≤ 1.8 near actors (blast light 36× flash), camera shake 0.35–0.5.
