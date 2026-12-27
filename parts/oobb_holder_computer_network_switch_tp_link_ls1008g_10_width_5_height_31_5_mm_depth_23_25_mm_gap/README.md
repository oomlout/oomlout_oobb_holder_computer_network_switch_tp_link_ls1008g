# TP-Link LS1008G switch holder

<!-- workshop:start -->
[Open assembly guide](https://oomlout.github.io/oomlout_oobb_holder_computer_network_switch_tp_link_ls1008g/parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Print project](working.3mf) · [Print layout](3dpr.stl)

**Before you print** — Measure the case including its feet. The example opening is 127.25 mm wide and 23.25 mm high.

[Recreate this exact design](README_AI.md) · [Project overview](../../readme.md)
<!-- workshop:end -->

[Project](../../readme.md) · [Assembly PDF](assembly/assembly_instructions.pdf) · [Save offline viewer](https://github.com/oomlout/oomlout_oobb_holder_computer_network_switch_tp_link_ls1008g/raw/main/parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/assembly/assembly_instructions.html) · [Inventory](assembly/parts.csv)

This holder uses a 149 × 74 mm base and two interchangeable straps. The four support screws are spaced 135 × 60 mm apart. The switch sits between the straps with both cable ends open.

**Check your case first.** The [manufacturer's dimensions](https://www.tp-link.com/uk/business-networking/litewave-switch/ls1008g/v1/) are 127 × 66.5 × 23 mm. The printed opening is 127.25 mm wide and 23.25 mm high. Measure your unit including its feet. Check that cables, indicators and vents remain accessible.

![Assembled and exploded views](3dpr_presentation.png)

## Parts

[Complete print STL](3dpr.stl) · [P1S project](working.3mf) · [Plate index](plates.yaml) · [Print layout SCAD](3dpr.scad) · [Fitted SCAD](assembly.scad)

[<img src="print_layout.png" alt="Bed orientation" width="420">](print_layout.png)

Print the complete layout once or use these individual files. The straps are identical. The numbered folders identify their installed positions. The P1S project uses one PLA slot with a 0.4 mm nozzle and 0.2 mm layers. The guide uses teal to distinguish the straps. Inspect the bridge layers above the hex pockets and screw heads in your slicer.

| Print | Quantity | Download | Orientation |
| --- | ---: | --- | --- |
| [Base plate](part_1/README.md) | 1 | [STL](part_1/3dpr.stl) · [SCAD](part_1/3dpr.scad) | Print flat with all four hex pockets against the bed and the countersinks open on top. |
| [Front strap](part_2/README.md) | 1 | [STL](part_2/3dpr.stl) · [SCAD](part_2/3dpr.scad) | Put the broad outer face on the bed with both feet pointing up. Fit at Y = -15 mm. |
| [Rear strap](part_3/README.md) | 1 | [STL](part_3/3dpr.stl) · [SCAD](part_3/3dpr.scad) | Print feet up. This strap matches the front strap. Fit at Y = +7.5 mm. |

### Supply separately

- 4 × [M3 hex nut](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3)
- 4 × [M3 x 25 mm socket cap](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_socket_cap_hex_head_black_m3_diameter_25_mm_length)
- 1 × [TP-Link LS1008G](https://www.tp-link.com/uk/business-networking/litewave-switch/ls1008g/v1/)

Measure socket screws under the head. The reference head is 5.5 mm across and 3 mm high. The nuts are 5.5 mm across flats and 2.4 mm thick. Check that the screws finish flush underneath the base.

## Support and fit

[Full-size A4 mounting template](mounting_template.pdf) · [Preview](mounting_template.png)

The four corner countersinks are on 135 × 60 mm centres. Print the PDF at 100% and measure the 50 mm bar. The crosshairs locate holes in the support. The M3 screws and nuts only join the straps to the base.

- The straps have no end stops. If the switch slides, use a thin removable grip pad and check the feet still sit flat.
- Use the four corner countersinks for the support. Select fixings to suit the support and keep the heads flush.

Install any support screws before placing the switch. Leave the ports and the power connector clear. The case drawing is a simplified envelope with illustrative port positions. Check the real plugs and cables before committing to a location.

## Assembly

### 1. Seat the four nuts

Turn the plate over and press four M3 nuts into the hex pockets. Keep them seated while turning the plate upright.

[<img src="assembly/cards/step_01.png" width="510" alt="Seat the four nuts">](assembly/cards/step_01.png)

### 2. Centre the switch

Set the switch on the flat top with cables unplugged. Point the ports towards the long edge opposite the two large holes.

[<img src="assembly/cards/step_02.png" width="510" alt="Centre the switch">](assembly/cards/step_02.png)

### 3. Place both straps

Lower the two straps over the case. Line their feet up with the nut pockets. All four feet must rest on the base without force.

[<img src="assembly/cards/step_03.png" width="510" alt="Place both straps">](assembly/cards/step_03.png)

### 4. Fit the four screws

Start all four socket screws from above. Tighten evenly by hand. Check the case can neither slide out nor rock before connecting cables.

[<img src="assembly/cards/step_04.png" width="510" alt="Fit the four screws">](assembly/cards/step_04.png)

AI-generated CAD illustrations. Physical fit, retention and load capacity remain untested.

[Source and build notes](README_AI.md) · [Piece records](pieces.json) · [Label](label_oomp.svg)
