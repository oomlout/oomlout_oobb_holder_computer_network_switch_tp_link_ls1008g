# Rebuilding the LS1008G holder

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/README.md) · [Part notes](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/README_AI.md) · [Edit inputs](config/part_details/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/working.yaml) · [Resolved record](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/working.yaml) · [Populated record](parts_source/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/working.yaml)

Full ID `oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap`

Input | Value
---|---
`model` | `TP-Link LS1008G`
`device_mm` | `[127, 66.5, 23]`
`port_count` | `8`
`width` | `10`
`height` | `5`
`depth` | `31.5`
`base_depth` | `4.5`
`strap_width` | `14`
`clear_width` | `127.25`
`clear_height` | `23.25`
`legacy_clear_height` | `22.75`
`corner_radius` | `5`
`join_x` | `67.5`
`mount_y` | `30`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad', 'part_2/3dpr.scad', 'part_3/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Check the 135 × 60 mm support pattern, the underside nut pockets and the plug release space. Verify that both straps reach the base. Measure the case including its feet. The example opening is 127.25 mm wide and 23.25 mm high.

[Layout SCAD](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/3dpr.scad) · [Layout STL](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/3dpr.stl) · [Printer project](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/working.3mf) · [Plate assignments](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/plates.yaml) · [Assembly PDF](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/assembly/assembly_instructions.pdf) · [First of 3 indexed pieces](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

Edit the [holder definition](config/part_details/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/working.yaml) and keep the taxonomy, folder name, instructions and dimension checks consistent. The three indexed pieces are the base and two copies of the same strap. The indices give each physical piece a separate label and download.

## Build

Use Python 3.12 with the project_base OOMP modules (including `oomp_populate_helper`) available on the import path. Install the packages in [requirements.txt](requirements.txt). The complete check uses OpenSCAD with Manifold, Blender, Bambu Studio and Microsoft Edge through Playwright. Run from the repository root with assertions enabled.

```powershell
python -m pip install -r requirements.txt
python -B action_make_all.py --filter ls1008g --slice --scad --browser
python -B -m unittest discover -s tests -v
```

`make_all.bat` and `working.py` also start the pipeline. Omit the filter to build the full catalogue. The default build creates the print projects. The optional flags slice both copies, recompile published CAD and exercise the offline viewer. To check existing files without rebuilding, run `python -B working_validate.py --slice --scad`.

1. [Populate](working_populate.py) reads the definition. [OOMP populate](working_oomp_populate.py) creates the source record. [OOMP](working_oomp.py) materialises the full ID and labels.
2. [OpenSCAD](working_scad.py) produces individual solids, the print layout and the installed model. [Print profiles](working_3mf.py) place all three objects on one P1S plate. [Template generation](working_template.py) draws the four mounting centres at full scale.
3. [Assembly checks](working_fit.py) position the printed pieces, switch and fasteners. [Rendering](working_render.py) uses the shared OOBB studio. [Assembly instructions](working_assembly.py) and [readmes](working_readmes.py) publish the guide, inventory and navigation.
4. [Validation](working_validate.py) checks geometry, print projects, template, documentation and embedded downloads. [Browser checks](working_browser.py) exercise the viewer.

## Geometry and limits

The [archived CAD](scad_output/base_10_width_5_height_31_5_mm_depth/3dpr.scad) and [original mesh](scad_output/base_10_width_5_height_31_5_mm_depth/3dpr.stl) have a 22.75 mm gap. The [LS1008G V1 specification](https://www.tp-link.com/uk/business-networking/litewave-switch/ls1008g/v1/) gives a 127 × 66.5 × 23 mm case. The new opening measures 127.25 × 23.25 mm. Raising the underside of each strap by 0.5 mm leaves 3.75 mm of material above the case, with the original 31.5 mm overall height and hole positions. The [37.5 mm draft](scad_output/base_10_width_5_height_37_5_mm_depth/3dpr.scad) has a different footprint and stays in the archive.

The base prints with nut pockets down and the straps with their feet up. The old file put the straps below the base. Each new object starts at Z = 0. The four M3 × 25 mm screws and M3 nuts attach the straps. Their local display models come from the [OOMP screw](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_socket_cap_hex_head_black_m3_diameter_25_mm_length) and [nut](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3) catalogues. The definition records their file hashes.

The collision test uses the full rectangular case envelope. The ports in the guide are illustrative. The test excludes the four mating screw and nut pairs because their display models omit thread detail. Measure your switch including its feet and check printed clearances, cable access and retention. The ends are open. Physical fit and load capacity have not been tested.

For separate support fixings, print the [A4 template](parts/oobb_holder_computer_network_switch_tp_link_ls1008g_10_width_5_height_31_5_mm_depth_23_25_mm_gap/mounting_template.pdf) at actual size. Confirm the 50 mm bar and 135 × 60 mm hole spacing against the printed base before marking the surface.
