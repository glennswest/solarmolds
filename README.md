# Stackable solar molds for a 48 × 48 inch CNC

## Rev D · Keyed seats and through-bolts

Each of the four concrete crossmembers now has a bolt at each end. The wider center casting gives neighboring beams separate bolt passages and about 115 mm of overlap each. Two drilling templates locate removable cores during casting.

[![Center joint with two individually bolted beam ends and recessed heads](rev-d/center-joint.png)](rev-d/guide.pdf)

**[Download Rev D](solar-mold-rev-d.zip)** · [Four-page drawing set](rev-d/guide.pdf) · [Cut list and assembly](rev-d/README.md) · [3D assembly](rev-d/cast-layout.step)

Run [A](rev-d/A-support-pair.dxf) six times, [B](rev-d/B-support-base.dxf) once and [C](rev-d/C-crossmember.dxf) once. The 13-layer center mold increases plywood use to four 4 × 8 ft sheets. Reuse five layers for both outer castings. The photos below illustrate earlier revisions.

**Unloaded fit prototype.** The bolts connect the concrete pieces. Ground anchorage, structural capacity, reinforcement, module attachments and wind resistance remain unverified. No tornado rating is claimed.

## Rev C · Concrete crossmembers and matching 15° supports

Two plywood molds make all seven pieces in the [dry-fit layout](rev-c/cast-layout.step). Cast three supports and four identical crossmembers. The two tabs inside each support frame form seats for the crossmembers. Both molds fit on two 4 × 8 ft sheets of plywood cut into four half sheets.

| Support mold with two seat tabs | Straight crossmember mold |
| --- | --- |
| ![Continuous contoured plywood frame with two tabs protruding into the cavity](docs/photos/seated-support.png) | ![Long narrow plywood form with a single rectangular casting cavity](docs/photos/crossmember.png) |
| Five frames on a solid backing | Four frames on a solid backing |

These are original AI-generated concept renders. Use the drawings for dimensions and hole positions.

**[Download Rev C](solar-mold-rev-c.zip)** · [Three-page drawing set](rev-c/guide.pdf) · [Cut list and assembly](rev-c/README.md) · [Support STEP](rev-c/support.step) · [Crossmember STEP](rev-c/crossmember.step)

Run [A](rev-c/A-support-pair.dxf) twice, [B](rev-c/B-support-base.dxf) once and [C](rev-c/C-crossmember.dxf) once. The default 1049 mm spacing assumes a 2278 × 1133 mm landscape panel. The [generator](rev-c/design.py) adjusts stock thickness and spacing.

**Fit prototype only.** The open seats allow lift-out. The design has no ground anchors, panel fasteners or verified wind resistance. Check actual panel clamp zones and obtain a structural design before installation.

## Rev B · Original support without crossmember seats

The files at the repository root and [original download](solar-mold.zip) are for Rev B. Keep its plain frames separate from Rev C.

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
