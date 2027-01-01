# Rev E · Flush crossmembers and a continuous outside face

![Reference panel on the assembled flush concrete frame](views/actual.jpg)

[Four-page guide](guide.pdf) · [Assembly STEP](cast-layout.step) · [Outer mold](support.step) · [Center mold](center.step) · [Beam mold](crossmember.step)

**Unloaded appearance and fit prototype.** These are CAD renders. No concrete has been poured or tested. The panel is a reference for proportions only. Do not use the drawings as a structural connection specification. They omit reinforcement, rated anchors, panel attachments and ground anchorage. The assembly has no verified wind or tornado resistance.

![Three supports with flush crossmembers and smooth outside walls](views/side.jpg)

The support bottom is continuous. Both support and beam tops meet at 110 mm above the bottom. The outer supports each have a solid outside wall one plywood layer thick. The beam ends stop 4 mm inside that wall. An 8 mm joint remains between the two beam ends at each center seat.

| Outside wall | Center seat with removable covers |
| --- | --- |
| ![The end of the beam disappears behind the plain outside face](views/end.jpg) | ![Two cover outlines level with the surrounding surface](views/joint.jpg) |

## The temporary screw comes out

The support is cast on its side. A temporary screw passes horizontally through the plywood seat tab and threads into a metal socket inside the cavity. Its mouth lies flush against the tab. The screw holds it in position during the pour. Withdraw the screw before separating the layers. **The socket stays in the concrete.** The permanent bolt goes down through the beam into the socket after the support is upright.

| Support mold with socket placeholders | Beam mold with stepped removable formers |
| --- | --- |
| ![Two metal sockets project into the support cavity from the plywood seat tabs](views/support.jpg) | ![Orange stepped formers cast the narrow bolt holes and wider recesses](views/cross.jpg) |

| Components separated for clarity | Bolts recessed before covers go on |
| --- | --- |
| ![Two bolts, two washers and two covers over the center seat](views/bolts.jpg) | ![Recesses in the beam tops with the bolt heads below the surface](views/open.jpg) |

The final bolt, washer and cover are accessible from above the beam before the panel goes on. The CAD uses a flat-bottom counterbore. Each cover sits on the head with 0.5 mm nominal radial clearance. Cover retention, sealing and removal hardware are unresolved. Expect visible seams and possible color variation.

## CNC work · 48 × 48 inch router

Four 4 × 8 ft sheets of 23/32 inch plywood yield eight half sheets. All jobs use the lower left origin in mm. Allow for kerf and keep the full sheet width along X. Use blanks at least 1217 × 1205 mm. Check actual stock before cutting. **Rev D parts and templates do not match.**

| DXF | Runs | Output per blank |
| --- | ---: | --- |
| [A](A-support-pair.dxf) | 6 | Two tabbed support frames |
| [B](B-support-base.dxf) | 1 | One solid backing and one plain open frame without seat tabs |
| [C](C-crossmember.dxf) | 1 | Four beam frames, one solid backing and three edge drilling guides |

1. Check travel, workholding and leads. Support frames are 1200 × 575.82. A 6.35 mm cutter requires tool-center X from 5.825 to 1212.175. Simulate each job. Keep the narrow rims and waste secure.
2. Bore BORE_7MM for the temporary M6 mold bolts and interpolate the JIG diameter layers for the guides. Cut PROFILE_INSIDE on the cavity side, then PROFILE_OUTSIDE and JIG_OUTSIDE externally. Keep the backing solid except for its mold bolt holes.
3. Mark a common tall-end datum, label both faces and number the tabbed frames 1 through 12. Seal the plywood and cut surfaces. Mark the face chosen for pouring before countersinking. The support mold takes 16 temporary fasteners and the beam mold takes 10. Select lengths for the measured stacks. Keep heads flush and support the backing flat.

## Second setup · drilling across the stacked edges

The CAD shows the finished edge bores. They are parallel to the plywood faces. The DXFs cut the guides flat. Use rigid perpendicular tooling and a scrap trial to check the registration. A loose plywood guide alone cannot control drift. All levels below exclude the solid backing.

- **Center mold.** Stack 12 tabbed frames. Place the 555 guide on the straight inner rim between the tall and short ends. Its start is 395 from the tall outside edge along X. The guide holes are 50 and 505 from its start. Each holder axis passes through its seat tab only, from the inner rim toward the cavity. Bore Ø11 across 102 at the seam between layers 2 and 3. Repeat at the seam between 10 and 11 by placing the guide across the last four layers. Leave the opposite wall intact.
- **Outer molds.** Start with the plain open frame against the backing. Place six tabbed frames above it with the drilled seam four tabbed layers above the plain frame. For example, use tabbed layers 7 through 12 in order. Axis height is five sheet thicknesses. The plain layer makes the uninterrupted outer face. For the opposite end mirror the entire mold left to right, including the backing and drilled pairs, with the plain layer still against the backing. Flip each drilled pair as a unit to preserve the mating bores and change the exposed countersink face as needed. Mark the tall end before each pour. Check that the two supports face inward with both tall ends at the same side of the panel.
- **Beam mold.** Stack four frames. Align both long guides with the outer left edge, centered on the seam between layers 2 and 3. The Ø14.5 guide drills only the bottom wall, 64 deep. The Ø32.5 guide drills only the opposite, top wall, 40 deep. Pass a stepped former through the larger hole. Its Ø14 pin crosses the cavity into the smaller hole. The Ø32 collar extends 18 into the cavity. Pull toward the large opening before stripping.

## Default casting sizes

| Casting | Quantity | Thickness | Nominal volume each |
| --- | ---: | ---: | ---: |
| Mirrored outer supports | 2 | 127.79 mm | 24.19 L |
| Center support | 1 | 219.08 mm | 41.18 L |
| Crossmembers | 4 | 73.03 mm | 6.01 L |

The seven pieces total about 113.62 L before waste. Plan mechanical handling. The mold has no draft. Verify release, grout sealing, socket protection and withdrawal of every holder and former on a trial piece. After appropriate curing, remove the holders and formers, then strip from the open side one layer at a time. The plain outer layer belongs against the backing so the seat tabs can withdraw.

## Hardware is illustrative

The eight smooth Ø20 × 36 cylinders stand in for commercial cast-in threaded sockets. A smooth cylinder provides no modeled mechanical key. **Do not fabricate or install this placeholder as an anchor.** Select a rated fixing with its actual anchorage geometry, embedment, edge distances, reinforcement and thread engagement checked for the concrete and loads. Rework the seat and bolt geometry if necessary. The section below the seat is 58 mm, leaving just 22 mm below this illustrative socket. The seat is deeper than Rev D despite the recovered underside recess.

The CAD shows temporary M10 × 120 holder envelopes, eight permanent M10 × 55 bolt envelopes, Ø24 × 2 washers, Ø32 × 18 recesses and Ø31 × 6 cosmetic covers. Threads, drive features and cover retention are omitted. No tightening torque, strength or load capacity is specified.

## Reproduce the geometry

Use a copy of this directory with SolidCraft CLI and Python 3.10 or later. Run `python3 -B design.py`, then `python3 -B check.py`. The .sc files are native SolidCraft models. To test another plywood thickness and beam length, pass the same arguments to both commands, for example `19.05 1050`. The generator covers thicknesses from 18 to 19.5 mm and beam lengths from 900 to 1100 mm. Regenerate all parts together because stock changes the seat width, bolt axes and guide dimensions. The PDF, README and images refer only to the default configuration. Run `python3 -B guide.py` with ReportLab for the default drawing set.

Checks cover interference, body volumes and closure, drill axis alignment and DXF profile geometry. They do not establish structural performance.
