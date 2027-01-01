# Stackable CNC molds for 15° solar panel supports

![Rev E panel concept with an unbroken outside brace and flush crossmembers](rev-e/views/actual.jpg)

## Rev E · Flush crossmembers and hidden fasteners

The outer brace now has a **continuous face and flat bottom**. Each beam stops behind the outside wall. The bolts go in from above and sit under removable concrete-colored covers. The CAD renders show the small seams that remain.

**[Download Rev E](solar-mold-rev-e.zip)** · [Section drawings](rev-e/guide.pdf) · [Molds and casting sequence](rev-e/README.md) · [Assembly STEP](rev-e/cast-layout.step)

![The frame without a panel, showing four beams flush with three supports](rev-e/views/side.jpg)

| Closed end of the outer support | Center joint with the covers in place |
| --- | --- |
| ![Smooth outer wall conceals the end of a beam](rev-e/views/end.jpg) | ![Flush beam ends with two faint cover outlines](rev-e/views/joint.jpg) |

A temporary screw holds each threaded insert against the plywood during casting. Remove the screw before stripping the mold. The insert stays in the concrete. [See the molds, stepped formers and exposed bolt recesses](rev-e/README.md#the-temporary-screw-comes-out).

**Appearance prototype only.** The inserts and covers are placeholders. Ground anchorage, reinforcement, panel attachments, wind resistance and structural capacity remain unverified. Rev E uses four sheets of plywood on a 48 × 48 inch router. Use only the files in [rev-e](rev-e/) for this version.

## Eight panels on nine supports · concept only

![Eight landscape panels in a continuous row on nine concrete supports](rev-d/views/corners-actual.jpg)

Each pair of neighbors shares **one wide support** where their frames meet. Seven shared supports plus two narrow end supports give nine total. Each panel would bear at four corners. This version omits the midpoint supports and crossmembers.

![Two panels lifted above their three supports with the shared center support in gold](rev-d/views/corners-panel.jpg)

The gold support carries the two adjacent panel ends. With all eight panels lifted away, the seven shared positions are easy to count.

![Seven gold interior supports between two gray end supports](rev-d/views/corners-assembled.jpg)

**Check the exact module before using this layout.** Eight 550 W modules total 4.4 kW. With 2,278 mm modules, the pictured row is 18.224 m before allowing for the seven required frame clearances. The frames touch in the render only. Four mounting points can be inset along the frame. Corner mounting needs specific approval for the module, attachment method and loads. For example, the [LONGi V14 manual, section 5](https://static.longi.com/Installation_Manual_for_LON_Gi_Solar_PV_Modules_V14_EN_4383c90006.pdf) specifies at least 10 mm between frames and lists mounting options by model.

The nine-support view is a layout study. It has no ties between supports, and its stability, anchorage and panel attachment are unresolved. The Rev D and E files model separate, single-panel assemblies.

<details>
<summary>Compare eight-panel layouts with crossmembers</summary>

| Layout | Supports | Beam pieces |
| --- | ---: | ---: |
| Eight separate Rev D bases | 24 | 32 |
| Shared seams with midpoint supports | 17 | 32 |
| Shared corners only | 9 | 0 |

**Shared seams with midpoints.** The seven gold supports replace seven pairs of narrow supports. The eight gray midpoint supports remain. This concept requires different beam lengths from the Rev D files.

![Eight panel row sharing one wide support at each seam](rev-d/views/shared-actual.jpg)
![Two lifted panels above five supports including a shared seam](rev-d/views/shared-panel.jpg)
![Teal beams connecting seventeen supports including seven highlighted seams](rev-d/views/shared-assembled.jpg)

**Independent Rev D bases.** These show the current molds repeated eight times with illustrative 20 mm gaps. Look for the seven pairs of narrow supports.

![Eight separate panel bases](rev-d/views/row-actual.jpg)
![Seven pairs of narrow supports visible between adjacent Rev D bases](rev-d/views/row-assembled.jpg)

</details>


## Rev D · Earlier through-bolt design

![Rev D concept showing the solar panel in position on the finished concrete base](rev-d/views/actual.jpg)

*Rev D concept render with the panel in its 15° position. Panel attachments and ground anchors are outside this fit study.*

Cut reusable, one-piece plywood frames on a **48 × 48 inch CNC**. Stack them on a solid backing to set the thickness of each concrete casting. **Rev D** uses three supports and four crossmembers with a through-bolt at each beam end.

**[Download Rev D](solar-mold-rev-d.zip)** · [Four-page drawing set](rev-d/guide.pdf) · [Cut list and assembly guide](rev-d/README.md) · [3D assembly](rev-d/cast-layout.step)

> **Unloaded fit prototype.** The eight bolts connect the concrete pieces to each other. The design does not provide ground anchors or panel attachments. Reinforcement, structural capacity and wind resistance remain unverified. There is no tornado rating.

## How the seven concrete pieces fit together

![Rev D with three gray supports running front to back and four teal beams running across them](rev-d/views/assembled.jpg)

**Three gray supports carry the panel. Four teal beams connect the supports.** Follow the front row from left to right. One beam ends at the wide middle support and a second beam starts there. The back row works the same way. Each beam has a bolt at both ends, for eight bolts in total.

These are renders of the Rev D CAD models. Teal highlights concrete beams. Orange highlights removable rods or bolt heads. The panel is a size reference. The hardware shapes are simplified.

### 1. Stack the plywood and form the holes

| Five frames above a solid backing | Removable rods across the cavity |
| --- | --- |
| ![Exploded stack of five one-piece plywood frames and the solid bottom board](rev-d/views/stack.jpg) | ![Two orange rods passing through opposite walls of the plywood mold](rev-d/views/cores.jpg) |

The support is **cast on its side**. The plywood stays in the shop. The two orange rods temporarily occupy the spaces where the bolts will go. The smaller holes around the rim are for the fasteners that hold the plywood together.

| The filled mold | The same casting separated from its mold |
| --- | --- |
| ![Concrete flush with the rim of the plywood support mold](rev-d/views/filled.jpg) | ![Exploded view showing how the two plywood tabs shape recesses in the concrete](rev-d/views/lift.jpg) |

The separated view shows how the shapes match. For stripping, withdraw the rods and remove the plywood layers individually. Turn the casting a quarter turn onto its long flat edge. The holes now run vertically through the two seats.

### 2. Match each mold to its finished part

| Plywood mold lying flat | Concrete part in its working orientation |
| --- | --- |
| ![Shallow support mold with two tabs along its inner rim](rev-d/views/support.jpg) | ![Narrow outer support standing upright with two recessed seats](rev-d/views/upright.jpg) |
| **Outer support** · Stack 5 frames. | Cast **2**. Each seat takes one beam end. |
| ![Deep support mold with the same outline and extra layers](rev-d/views/wideform.jpg) | ![Wide center support with two holes in each seat](rev-d/views/wide.jpg) |
| **Center support** · Stack all 13 frames. | Cast **1**. Each seat takes two beam ends. |
| ![Long plywood beam mold with steps near both ends](rev-d/views/cross.jpg) | ![Concrete crossmember with a stepped underside and a hole near each end](rev-d/views/beam.jpg) |
| **Crossmember** · Stack 4 beam frames. | Cast **4**. The stepped ends rest on the seats. |

The two support molds above are different heights of the **same stack**. Cast the wide center first, then reuse five frames for the two outer supports.

### 3. See where the beams land

| Beams above the seats | Two ends sharing the center seat |
| --- | --- |
| ![Four beams aligned above two rows of seats on three supports](rev-d/views/place.jpg) | ![Close view of two separate bolts and the narrow gap between the beam ends](rev-d/views/joint.jpg) |

The beams stop **8 mm apart**. Each end bolts to the support underneath it. No bolt runs horizontally from one beam into the next.

| Exploded detail through the center seat | Looking up from underneath |
| --- | --- |
| ![Two orange bolts below a cutaway of the gray seat, with separate washers and nuts above the teal beams](rev-d/views/bolts.jpg) | ![Two bolt heads and washers recessed into the underside of the center support](rev-d/views/bottom.jpg) |

Each bolt goes **up** through a lower washer, the support and one beam. A second washer and nut go on top. The underside recess keeps the bolt head above the ground plane. Leave access below the support for assembly.

### 4. See where the panel sits

![Panel lifted to show the high and low bearing surfaces on each support](rev-d/views/panel.jpg)

The panel rests on the **high and low ends of the gray supports**. The beams sit lower, in the open space beneath the panel. Panel fasteners and ground anchors are outside this prototype.

<details>
<summary>Dimensioned center joint and overlap</summary>

Each end overlaps the center support by about 115 mm. The default layout assumes a 2,278 × 1,133 mm landscape panel. Verify the actual panel’s mounting zones before choosing support positions.

[![Section through a center seat showing two beam ends, an 8 mm gap and two bolts with recessed heads](rev-d/center-joint.png)](rev-d/guide.pdf)

</details>

## Rev D cutting plan

Use **four 4 × 8 ft sheets of 23/32 inch plywood**. Crosscut them into eight half sheets, one per run. Use the DXFs in [rev-d](rev-d/). The loose DXFs at the repository root belong to Rev B.

| CNC job | Runs | Output per run |
| --- | ---: | --- |
| [A · Support frames](rev-d/A-support-pair.dxf) | 6 | Two one-piece frames |
| [B · Support frame and backing](rev-d/B-support-base.dxf) | 1 | One frame and one solid backing |
| [C · Crossmember mold and templates](rev-d/C-crossmember.dxf) | 1 | Four beam frames, one backing and two drilling templates |

Measure the plywood before cutting. The DXFs use millimetres. With a ¼ inch bit, the support profile needs 47.49 inches of X travel. Check the machine limits and clamp clearance in CAM.

The drilling templates are for a **second setup**. They locate removable cores across the assembled plywood stack so the bolt passages form during the pour. See the [core placement instructions](rev-d/README.md#form-the-vertical-bolt-passages) before assembling the molds.

## Rev D casting plan

Reuse the same 13 support frames and backing. Cast the center first, then use five of those frames for each outer support. The backing is separate from the frame counts.

| Casting and STEP model | Quantity | Frames per pour | Concrete per pour |
| --- | ---: | ---: | ---: |
| [Wide center support](rev-d/center.step) | 1 | 13 | 44.44 L |
| [Outer support](rev-d/support.step) | 2 | 5 | 17.09 L |
| [Keyed crossmember](rev-d/crossmember.step) | 4 | 4 | 7.41 L |

Allow about **108.25 L** of concrete before waste. Plan mechanical handling for the center casting. For different stock thicknesses or beam lengths, [regenerate the matching CAD, templates and DXFs](rev-d/README.md#regeneration) together.

## Earlier revisions

The images below are concept renders of earlier designs. Keep each revision’s frames, templates and drawings together.

<details>
<summary>Rev C · Drop-in crossmembers and matching 15° supports</summary>

Two plywood molds make all seven pieces in the [dry-fit layout](rev-c/cast-layout.step). Cast three supports and four identical crossmembers. The two tabs inside each support frame form seats for the crossmembers. Both molds fit on two 4 × 8 ft sheets of plywood cut into four half sheets.

| Support mold with two seat tabs | Straight crossmember mold |
| --- | --- |
| ![Continuous contoured plywood frame with two tabs protruding into the cavity](docs/photos/seated-support.png) | ![Long narrow plywood form with a single rectangular casting cavity](docs/photos/crossmember.png) |
| Five frames on a solid backing | Four frames on a solid backing |

These are original AI-generated concept renders. Use the drawings for dimensions and hole positions.

**[Download Rev C](solar-mold-rev-c.zip)** · [Three-page drawing set](rev-c/guide.pdf) · [Cut list and assembly](rev-c/README.md) · [Support STEP](rev-c/support.step) · [Crossmember STEP](rev-c/crossmember.step)

Run [A](rev-c/A-support-pair.dxf) twice, [B](rev-c/B-support-base.dxf) once and [C](rev-c/C-crossmember.dxf) once. The default 1049 mm spacing assumes a 2278 × 1133 mm landscape panel. The [generator](rev-c/design.py) adjusts stock thickness and spacing.

**Fit prototype only.** The open seats allow lift-out. The design has no ground anchors, panel fasteners or verified wind resistance. Check actual panel clamp zones and obtain a structural design before installation.

</details>

<details>
<summary>Rev B · Original support without crossmember seats</summary>

The loose DXF and CAD files at the repository root and [original download](solar-mold.zip) are for Rev B. Keep these plain frames separate from the later revisions.

Cast a concrete support for a 15° solar panel using five CNC-cut plywood frames. Each layer is one continuous piece. The solid backing follows the same outside contour and shares all 16 bolt holes.

| Plywood mold | Solar panel on two cast bases |
| --- | --- |
| ![Stacked plywood frames bolted to a matching backing, with the casting cavity facing up](docs/photos/plywood-mold.png) | ![Side view of a solar panel spanning the high and low pads of two concrete supports](docs/photos/solar-bases.png) |

Both images are AI-generated concept renders. The prototype has yet to be cast or tested. The panel view illustrates the intended tilt and omits anchorage details.

See the [dimensioned drawings and assembly guide](solar-mold.pdf) for the cutting profiles and bolt positions. All dimensions are in millimetres.

### Budget plywood build

Buy two flat 48 × 96 in sheets of 23/32 in plywood with sound edges. Crosscut across the long axis allowing for saw kerf. Use three half sheets, leaving the fourth for spares. If buying half sheets compare the price for three. Inspect for voids at the narrow 20 mm ends and seal all exposed wood. Actual stock thickness governs pour depth.

| Job | Runs | Output per blank |
|---|---:|---|
| A-mm.dxf | 2 | Two single-piece frames |
| B-mm.dxf | 1 | One single-piece frame and one solid backing |

Five frames at 18.25625 give 91.28 mm and about 17.99 L. True 19.05 mm stock gives 95.25 mm and 18.77 L. The backing adds no pour depth. Use extra-layer-mm.dxf only to cut additional individual frames.

The optional one-inch CAD assembly uses four frames and a backing all at 25.4 mm. For this version run A twice and backing-mm.dxf once on a separate offcut. Four frames produce 101.6 mm and about 20.02 L. The backing can be a different thickness if supported flat. With MDF, completely seal faces, edges, holes and countersinks before exposure to water. Reject swollen or distorted parts. Trial the release before planning repeat use.

### CAM and assembly

1. DXFs use lower left stock zero, 1:1 mm. Use blanks at least 1217 × 1205 for jobs A and B, or 1217 × 605 for a single part file. Keep the uncut 48 in width along X. Part envelope 1200 × 575.82. The blank dimensions assume flush hold-down and no added lead-in allowance.
2. For a 6.35 mm cutter the tool center spans X 5.825 to 1212.175 and Y 16.825 to 1198.996 on paired jobs. Confirm actual machine limits, clearances, spoilboard and hold-down. Do not add outward leads at the narrow margins. Simulate the toolpaths, including any lead moves. Set feeds, stepdown and cut depth for your tooling and measured sheet.
3. Bore BORE_7MM through, then cut PROFILE_INSIDE on the cavity side, then PROFILE_OUTSIDE on the waste side. Retain the frame, center waste and perimeter with tabs or equivalent hold-down. The solid backing intentionally has no inside path. Countersink only the top frame to match M6 flat heads.
4. Dry stack without glue. Align the cavity edges carefully using a straightedge. Use 16 M6 bolts with washers and nuts below. Choose length from the actual full stack plus hardware and thread allowance. Support the backing continuously with recesses for nuts. Seal seams and use a compatible form release. Trial-fill to check movement and leaks before screeding level.
5. Once the concrete has sufficient stripping strength, support it, remove fasteners and lift one frame straight off at a time. There is no draft. Seepage between layers or misalignment can lock the casting in place. Avoid levering on the pads.

### Design limits and reproduction

The supplied photos and 15° angle guided this prototype. The original dimensions could not be confirmed. Verify the 1160 length and the pad spacing with the actual panel. The pads have no anchor features. No physical casting, load rating, reinforcement or anchorage design has been verified.

Run python3 generate.py with SolidCraft CLI to regenerate the default model, report and DXFs. Optional arguments are frame thickness in mm and layer count, e.g. python3 generate.py 25.4 4. Run in a separate directory for variants. The two CNC jobs always describe the same 2D profiles. Run python3 verify.py for the layout comparison. Run python3 drawings.py with ReportLab for the default Rev B drawing set.

</details>
