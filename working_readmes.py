"""Build navigation and instructions from the active holder definition."""
from pathlib import Path
import shutil

from catalogue import ROOT,records
from working_populate import URL
from working_oomp import write_text

NOTICE = "AI-generated CAD illustrations. Physical fit, retention and load capacity remain untested."


def publish(folder,p):
    d = p["oobb_details"]
    rel = folder.relative_to(ROOT).as_posix()
    link = f"{URL}/raw/main/{rel}/assembly/assembly_instructions.html"
    model = d["model"]
    case = " × ".join(f"{n:g}" for n in d["device_mm"])
    source = d["hardware"]["switch"]["identity_source"]
    pitch = f"{2*d['join_x']:g} × {2*d['mount_y']:g}"
    w,h = 15*d["width"]-1,15*d["height"]-1
    summary = f"""This holder uses a {w:g} × {h:g} mm base and two interchangeable straps. The four support screws are spaced {pitch} mm apart. The switch sits between the straps with both cable ends open.

**Check your case first.** The [manufacturer's dimensions]({source}) are {case} mm. The printed opening is {d['clear_width']:g} mm wide and {d['clear_height']:g} mm high. Measure your unit including its feet. Check that cables, indicators and vents remain accessible."""
    parts = []
    for piece in d["printed_pieces"]:
        leaf = f"part_{piece['index']}"
        parts.append(f"| [{piece['name']}]({leaf}/README.md) | 1 | [STL]({leaf}/3dpr.stl) · [SCAD]({leaf}/3dpr.scad) | {piece['note']} |")
    supply = []
    for item in d["hardware"].values():
        supply.append(f"- {item['quantity']} × [{item['name']}]({item['identity_source']})")
    steps = []
    for i,step in enumerate(d["steps"],1):
        steps.append(f"""### {i}. {step['title']}

{step['action']}

[<img src="assembly/cards/step_{i:02d}.png" width="510" alt="{step['title']}">](assembly/cards/step_{i:02d}.png)""")
    guide = "\n\n".join(steps)
    supplied = "\n".join(supply)
    rows = "\n".join(parts)
    checks = "\n".join("- "+line for line in d["details"][2:])
    mounting = f"""## Support and fit

[Full-size A4 mounting template](mounting_template.pdf) · [Preview](mounting_template.png)

The four corner countersinks are on {pitch} mm centres. Print the PDF at 100% and measure the 50 mm bar. The crosshairs locate holes in the support. The M3 screws and nuts only join the straps to the base.

{checks}

Install any support screws before placing the switch. Leave the ports and the power connector clear. The case drawing is a simplified envelope with illustrative port positions. Check the real plugs and cables before committing to a location."""
    write_text(ROOT/"readme.md",f"""# {d['title']}

{summary}

[![Assembled and exploded views]({rel}/3dpr_presentation.png)]({rel}/README.md)

## Print and assemble

[Print all three parts]({rel}/3dpr.stl) · [Editable P1S plate](output/main/working.3mf) · [Print settings](output/main/README.md) · [Individual parts]({rel}/README.md#parts)

[Four illustrated steps]({rel}/README.md#assembly) · [Assembly PDF]({rel}/assembly/assembly_instructions.pdf) · [Download offline viewer]({link}) · [Parts CSV]({rel}/assembly/parts.csv) · [Full-size mounting template]({rel}/mounting_template.pdf)

{d['note']} Supply four M3 × 25 mm socket cap screws and four M3 hex nuts. Choose separate support fixings for your mounting surface. The straps have no end stops. Check the switch cannot slide out before use.

## Version notes

{d['history']}

[OOBB navigation](navigation_oobb/README.md) · [Rebuild and verification](README_AI.md) · [OOBB conventions](https://github.com/oomlout/oomlout_oobb_version_5)

{NOTICE}
""")
    write_text(folder/"README.md",f"""# {d['title']}

[Project](../../readme.md) · [Assembly PDF](assembly/assembly_instructions.pdf) · [Save offline viewer]({link}) · [Inventory](assembly/parts.csv)

{summary}

![Assembled and exploded views](3dpr_presentation.png)

## Parts

[Complete print STL](3dpr.stl) · [P1S project](working.3mf) · [Plate index](plates.yaml) · [Print layout SCAD](3dpr.scad) · [Fitted SCAD](assembly.scad)

[<img src="print_layout.png" alt="Bed orientation" width="420">](print_layout.png)

Print the complete layout once or use these individual files. The straps are identical. The numbered folders identify their installed positions. The P1S project uses one PLA slot with a 0.4 mm nozzle and 0.2 mm layers. The guide uses teal to distinguish the straps. Inspect the bridge layers above the hex pockets and screw heads in your slicer.

| Print | Quantity | Download | Orientation |
| --- | ---: | --- | --- |
{rows}

### Supply separately

{supplied}

Measure socket screws under the head. The reference head is 5.5 mm across and 3 mm high. The nuts are 5.5 mm across flats and 2.4 mm thick. Check that the screws finish flush underneath the base.

{mounting}

## Assembly

{guide}

{NOTICE}

[Source and build notes](README_AI.md) · [Piece records](pieces.json) · [Label](label_oomp.svg)
""")
    write_text(folder/"ASSEMBLY.md",f"""# {model} assembly

[Print files](README.md#parts) · [PDF](assembly/assembly_instructions.pdf) · [Download viewer]({link})

{supplied}

{mounting}

{guide}

{NOTICE}
""")
    write_text(folder/"README_AI.md",f"""# {model} source

Edit the [holder definition](../../config/part_details/{folder.name}/working.yaml). Keep the three physical piece numbers stable. Run the [complete build](../../README_AI.md) after changing dimensions, hardware or instructions.

[Source record](../../parts_source/{folder.name}/working.yaml) · [Part data](working.yaml) · [Digital checks](verification.json)
""")
    nav = ROOT/"navigation_oobb"
    leaf = nav/folder.name
    leaf.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(folder/"3dpr.stl",leaf/"3dpr.stl")
    write_text(nav/"README.md",f"# OOBB switch holders\n\n[{model}]({folder.name}/README.md)\n")
    write_text(leaf/"README.md",f"# {model}\n\n[Print the set](3dpr.stl) · [Assembly and individual parts](../../{rel}/README.md)\n")


def main(**kwargs):
    for folder,p in records(ROOT,kwargs.get("filter","")):
        publish(folder,p)


if __name__=="__main__":
    main()
