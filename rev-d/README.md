# Rev D · Keyed and bolted fit prototype

[Drawing set](guide.pdf) · [Assembly STEP](cast-layout.step) · [Outer support mold](support.step) · [Wide center mold](center.step) · [Beam mold](crossmember.step)

![Section showing two beam ends held independently to one wide center support](center-joint.png)

**For unloaded fit trials only.** The through-bolts connect the pieces to each other. They do not anchor the assembly to the ground. No structural capacity, reinforcement, concrete strength, panel clamps, foundation, wind resistance or tornado performance has been established. The geometry leaves only 58 mm of concrete vertically between the seat and the underside relief. Have the joint, reinforcement, handling, mounting and site loads engineered before any load-bearing use. Hardware sizes below describe clearance models only.

## What changed

- Each crossmember rests in a 100 mm wide, 32 mm deep seat. The beam has a dropped middle with shoulders just inside the supports. The seat locates the member across its width. The shoulders limit lengthwise travel after clearance is taken up. The bolt captures the end vertically.
- Two beam ends share each center seat, each with its own passage. A 237.33 mm wide center support and 8 mm end gap give 114.67 mm nominal overlap per end before corner rounds. Rev C had about 43 mm. The 91.28 mm outer supports each take a single beam at each seat.
- The joint uses local hardware without continuous metal rails. The default sketch assumes a 2278 × 1133 mm landscape module. The beam pair spans 2188 mm. The four bolt axes along the row are 69.025, 1020.975, 1167.025 and 2118.975 mm from the left beam end. Verify the module's permitted mounting locations independently.

## Material and CNC jobs

Use four full 48 × 96 inch sheets of nominal 23/32 inch plywood, crosscut into eight half sheets. This doubles the sheet count from Rev C to make the wider center in one pour. Reuse the same backing and frames between pours. Use Rev D files throughout. The pocket profiles differ from Rev C.

| Job | Runs | Output per half sheet |
| --- | ---: | --- |
| [A](A-support-pair.dxf) | 6 | Two complete support frames |
| [B](B-support-base.dxf) | 1 | One support frame and one solid contoured backing |
| [C](C-crossmember.dxf) | 1 | Four beam frames, one backing and two edge drilling templates |

All dimensions are mm. Origin is lower left. Keep the full width along X and allow for saw kerf. Jobs fit blanks at least 1217 × 1205. The support outline is 1200 × 575.82 and beam outline 1170 × 178. With a 6.35 cutter, A and B require tool-center X from 5.825 to 1212.175. Check travel, stock flatness, workholding, leads and spoilboard clearance. Simulate before machining.

1. Bore BORE_7MM through for the temporary M6 mold bolts. Interpolate JIG_16_5MM through the two rectangular drill templates on C. The template holes are separate from the mold bolts.
2. Cut PROFILE_INSIDE on the waste side inside the cavity, then PROFILE_OUTSIDE and JIG_OUTSIDE externally. Retain the centers and narrow rims during cutting. Do not remove the seat tabs or bottom pocket tabs. The backing has no cavity cut.
3. Seal the plywood, including cut edges. Stack the frames aligned on each backing, counting from frame 1 immediately above the backing. Countersink only the top layer for flat heads. Use 16 M6 fasteners for the support mold and 10 for the beam mold with washers and nuts beneath. Select lengths against actual stack height. Allow for the deep center stack and the shorter outer stacks. Support the backing on a flat platform with fastener clearance.

## Form the vertical bolt passages

The CNC profiles are the first setup. **The removable cores run across the side-pour molds, parallel to the plywood faces.** The passages become vertical when the castings stand upright. The STEP molds show the finished edge bores. The templates locate them in a second setup.

- Check the stock first. Files assume uniform 18.25625 mm thickness. Use a scrap stack to check drill alignment, splitting, core withdrawal and seal thickness. A 16.5 bore through a single layer leaves less than 1 mm of wood per face. Support both faces, use a rigid perpendicular guide and reject damaged layers. A plywood template alone cannot control drill angle through this depth.
- Support mold: align the 1200 template on the straight outside edge with its left end flush at the tall end. Align its lower edge with the bottom face of frame 1, excluding the backing. The guide centers are 445 and 900 from the left. Drill each Ø16.5 transverse passage through both walls on one axis at mid-thickness of frame 3. For the center mold repeat with the guide starting at the bottom face of frame 9, centering the second pair in frame 11. Keep the station order and tall-end datum when working from the opposite side.
- Beam mold: align the 1170 template on the straight edge of the four-frame stack, excluding its backing. Both guide centers are 109.025 from their respective ends. Bore across both walls at the frame 2/3 seam. Clamp the layers together during drilling.
- Test smooth Ø16 removable formers through both walls. Leave accessible ends, seal against leakage and secure against movement. Use compatible release. Plan removal before pouring. Withdraw formers along their axes before lifting any frame. Do not drill the cured concrete to correct a mismatch.

## Casting sequence and fit

| Part | Frames above backing | Quantity | Approx. litres each |
| --- | ---: | ---: | ---: |
| Center support | 13 | 1 | 44.44 |
| Outer support | 5 | 2 | 17.09 |
| Keyed beam | 4 | 4 | 7.41 |

Total nominal cavity volume is 108.25 L before waste. The center casting is heavy. Plan mechanical handling and stable supports before casting. Test the zero-draft release. After adequate curing, remove the cores, unbolt the form and lift one frame at a time. For each outer pour use frames 1–4 plus the original countersunk top frame. This keeps frame 3 and omits frame 11.

The dry-fit CAD represents eight M12 × 160 bolts, 16 washers (Ø37 outside, Ø13 inside, 3 thick) and eight nuts. Hex parts use round clearance envelopes and threads are omitted. At each connection the head and lower washer sit in the 20 deep underside relief. The model leaves 9 below the head. A 160 bolt cannot be introduced from underneath a support sitting on the ground. Provide underside access on a stable fixture and plan bolt placement before setting the pieces down. Allow wrench access and check actual hardware. The bolt passes through the support and beam, then the upper washer and nut. No tightening torque or preload has been specified. Check the fit before installing any panel. Do not force misaligned concrete components together.

## Regeneration

Run from this directory with SolidCraft CLI on PATH. Use a copy for variants. The second argument is now **beam length**, not Rev C support pitch.

```sh
python3 -B design.py
python3 -B check.py
```

For example, pass `19.05 1050` to both scripts to model 19.05 stock and 1050 beams. Supported inputs are 18–19.5 stock and 900–1100 length. Regenerate all jobs together. A change in stock moves the passage centers. The PDF, illustration and dimensions above cover the default only. Use ReportLab with `python3 -B guide.py` for the default drawing set.

The generator checks CAD body volumes, closure, sketch constraints and interference. The DXF test compares outlines, arc directions, jig locations and hole centers to the design. These checks cover nominal geometry only.
