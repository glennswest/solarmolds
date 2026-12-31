# Rev C · Concrete crossmember prototype

[Dimensioned drawings](guide.pdf) · [Seven-piece dry fit](cast-layout.step)

The molds make three identical supports and four identical concrete crossmembers by repeated casting. Two crossmembers meet at each of the center support's open seats. The seats locate the pieces across their width. They allow lift-out and sliding along the member. This prototype has no positive tie between supports.

**Use this revision for geometry and fit trials only.** Panel attachments, ground anchorage, bearing capacity, reinforcement, handling, wind loads and tornado resistance have not been designed or tested. Verify panel clamp zones and mounting details for the actual module. A structural design is needed before loading the castings or deploying an array.

## Cut two molds on a 48 × 48 inch machine

Use four half sheets from two full 23/32 inch plywood sheets. Crosscut across the long dimension. Keep the full width along X. Allow for saw kerf. The supplied lower-left-origin jobs fit blanks at least 1217 × 1205 mm. All DXFs are in millimetres with no cutter compensation.

| File | Runs | Pieces per run |
| --- | ---: | --- |
| [A](A-support-pair.dxf) | 2 | Two continuous support frames |
| [B](B-support-base.dxf) | 1 | One support frame and one solid backing |
| [C](C-crossmember.dxf) | 1 | Four continuous crossmember frames and one solid backing |

Rev B frames have no seat tabs. Use Rev C frames for all five support layers. The Rev B backing can be reused. Each mold takes one backing, with no cutout in that layer.

1. Check profile dimensions in CAM. Support exterior is 1200 × 575.82 and crossmember exterior is 1123 × 160. With a 6.35 mm cutter the largest jobs require tool center X from 5.825 to 1212.175. Verify travel, lead moves, cutter reach, stock and hold-down before machining.
2. Bore BORE_7MM first. Cut PROFILE_INSIDE on the cavity side and PROFILE_OUTSIDE on the scrap side. Keep the center waste secured. Leave both seat tabs attached. The tabs occupy what will become the two recesses in the casting.
3. Seal faces, edges and bores. Align the stack along the cavity edges. Use 16 M6 bolts for the support and 10 for the crossmember, with countersinks in the top layer only. Select lengths for the measured stack and hardware. Support the backing flat with clearance for nuts.
4. Seal joints and apply compatible release. Both molds have straight walls without draft. Trial the release and dimensional fit before repeating. After sufficient curing, support the casting, unbolt and lift the frames individually.

## Nominal dry fit

The 2278 × 1133 × 35 reference envelope represents a landscape panel. It is a sizing assumption for this prototype. The three support centerlines sit 90, 1139 and 2188 from one panel end. The 1160 support runs across the panel's short axis. Center the panel projection on that run. Pad locations have no embedded fasteners.

- The support mold yields a 91.28 thick casting, about 17.40 L. Seat centers are 425 and 880 from the tall end. Each seat is 100 wide and 32 deep with an 84 flat between R8 rounds.
- The crossmember mold yields a 1043 × 80 × 73.03 casting, about 6.09 L. The four-layer dimension runs across the seat. The 80 dimension is vertical. The nominal allowance across the flat is 5.49 on each side.
- Each member starts and ends 3 short of a support centerline, leaving a 6 gap between facing ends. Rounded corners reduce contact near each end. Casting variation and shrinkage are unverified. Total cavity volume for the seven pieces is about 76.6 L.

## Files and checks

[Support STEP](support.step) · [Crossmember STEP](crossmember.step) · [Assembly STEP](cast-layout.step). Each has a native SolidCraft .sc file alongside it.

From this folder run `python3 -B design.py` with SolidCraft CLI on PATH, then `python3 -B check.py`. For a different stock thickness and support spacing, run both scripts in a copy with matching arguments, for example `python3 -B design.py 19.05 1050` and `python3 -B check.py 19.05 1050`. The second argument sets support pitch. Member length equals pitch minus 6. Stock range is 17 to 19.5 and pitch range is 800 to 1100. Change pitch through the generator so all models and jobs stay aligned. The guide is for the default dimensions only. Rebuild it with ReportLab and `python3 -B guide.py` using default settings.

The generator checks closed solids, sketch constraints, calculated volumes and CAD interference. The DXF check compares the exported contours, arc directions and bores against the design. These checks do not establish structural performance.
