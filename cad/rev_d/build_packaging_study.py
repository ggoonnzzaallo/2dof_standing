"""Generate the Rev D PCB envelope and compact base study in millimeters."""

from pathlib import Path

import cadquery as cq


HERE = Path(__file__).resolve().parent
WIDTH, DEPTH = 66.0, 62.0
FLOOR, WALL = -10.4, 1.2
BOARD_POSITION = cq.Vector(0, -15.3, -9.6)
BOARD_SCREWS = [(13.5, -8), (-13.5, 11.5)]
LID_SCREWS = [(-27.0, -23.5), (23.5, 27.3)]


def box(size, center):
    return cq.Workplane("XY").box(*size).translate(center).val()


def rounded_base(width, depth, height, z, radius):
    return (
        cq.Workplane("XY", origin=(0, 0, z))
        .box(width, depth, height, centered=(True, True, False))
        .edges("|Z").fillet(radius)
    )


def cylinder(x, y, z, diameter, height):
    return cq.Solid.makeCylinder(diameter / 2, height, cq.Vector(x, y, z))


def add_all(assembly, parts):
    for label, shape, color in parts:
        assembly.add(shape, name=label, color=cq.Color(color))


def main():
    board = box((34, 29, 1.6), (0, 0, 0.8))
    for x, y in BOARD_SCREWS:
        board = board.cut(cylinder(x, y, -0.1, 2.3, 1.8))

    usb = box((9, 7.2, 3.4), (-10, -12.1, 3.3))
    switch_body = box((8, 3, 3), (9, -13, 3.1))
    switch_actuator = box((6, 3.2, 1.8), (9, -15.4, 3.1))
    led = box((2.2, 2.2, 2), (0, -14.6, 2.6))
    board_parts = [
        ("PCB 34 x 29 x 1.6", board, "#2f855a"),
        ("USB-C receptacle envelope", usb, "#c2c8cc"),
        ("Slide switch body envelope", switch_body, "#64748b"),
        ("Slide travel envelope", switch_actuator, "#4b5563"),
        ("Status indicator envelope", led, "#fbbf24"),
        ("Lower servo header envelope", box((8, 4, 3.5), (-6.25, -0.6, 3.35)), "#1e3a5f"),
        ("Upper servo header envelope", box((8, 4, 3.5), (6.25, -0.6, 3.35)), "#1e3a5f"),
        ("Battery header envelope", box((5.8, 4, 3.5), (14.2, 3.5, 3.35)), "#9b3125"),
        ("Controller component allowance", box((8, 7, 1.7), (0, -6.7, 2.45)), "#303940"),
        ("Power component allowance", box((6.5, 5, 4), (-12.5, -5.5, 3.6)), "#303940"),
    ]
    pcb = cq.Assembly(name="Rev D controller envelope")
    add_all(pcb, board_parts)

    outer = rounded_base(WIDTH, DEPTH, 12, -12, 5).edges("<Z").fillet(1).val()
    cavity = rounded_base(WIDTH - 2 * WALL, DEPTH - 2 * WALL, -FLOOR + 1, FLOOR, 5 - WALL).val()
    cup = outer.cut(cavity)
    windows = [
        box((10, 4, 4.3), (-10, -30.4, -6.3)),
        box((7, 4, 2.5), (9, -30.4, -6.5)),
        box((2.8, 4, 2.6), (0, -30.4, -7.0)),
    ]
    for window in windows:
        cup = cup.cut(window)

    # The side wall locates one end of the pack. An opening between the front
    # stops leaves room to route a lead to the board.
    for x in (-19, 19):
        cup = cup.fuse(box((15, 1.2, 1.4), (x, 4.1, -9.8)))
    cup = cup.fuse(box((35, 1.2, 1.4), (0, 25.1, -9.8)))
    for y in (9, 20):
        cup = cup.fuse(box((1.2, 3, 1.4), (29.2, y, -9.8)))

    # Pilot diameters follow the working C3 printed fasteners.
    for x, local_y in BOARD_SCREWS:
        y = local_y + BOARD_POSITION.y
        cup = cup.fuse(cylinder(x, y, FLOOR - 0.1, 4, 0.9))
        cup = cup.cut(cylinder(x, y, FLOOR - 0.9, 2, 1.9))
    boss_diameters = (7.6, 5.2)
    boss_ties = [box((6, 3.2, 7.3), (-30, -23.5, -6.85)), box((3.2, 4, 7.3), (23.5, 29, -6.85))]
    for (x, y), diameter, tie in zip(LID_SCREWS, boss_diameters, boss_ties):
        cup = cup.fuse(cylinder(x, y, FLOOR - 0.1, diameter, -FLOOR + 0.1), tie)
        cup = cup.cut(cylinder(x, y, -8.6, 2, 8.7))
    cup = cup.clean()

    # Reuse the robot-side structure in assembly coordinates, including the
    # short C3 gussets. The new plate overlaps the extracted mount by 0.1 mm.
    c3_lid = cq.importers.importStep(str(HERE.parent / "electronics_pod/base_modified.step")).val()
    mount = c3_lid.intersect(box((38, 42, 50), (0, 0, 26.9)))
    lid = rounded_base(WIDTH, DEPTH, 2, 0, 5).val().fuse(mount).clean()
    for x, y in LID_SCREWS:
        lid = lid.cut(cylinder(x, y, -0.1, 2.4, 2.2))
    lid = lid.cut(box((10, 7, 2.3), (21, -8, 1)))

    pack = box((59.5, 19, 7.5), (-1.6, 14.5, FLOOR + 3.75))
    cable_plugs = [
        ("Lower servo mated plug keepout", box((9, 13.5, 6.6), (-6.25, -10.7, -4.7)), "#568fa0"),
        ("Upper servo mated plug keepout", box((9, 13.5, 6.6), (6.25, -10.7, -4.7)), "#568fa0"),
        ("Battery mated plug keepout", box((5.8, 9, 6.8), (14.2, -10.3, -4.6)), "#ed8d6b"),
    ]
    installed_board = [(label, part.translate(BOARD_POSITION), color) for label, part, color in board_parts]
    contents = installed_board + cable_plugs + [("500 mAh reference pack envelope", pack, "#437bba")]

    for label, part, _ in contents:
        assert part.isValid(), label
        assert part.intersect(cup).Volume() < 0.001, (label, "cup interference")
        assert part.intersect(lid).Volume() < 0.001, (label, "lid interference")
    for label, plug, _ in cable_plugs:
        assert plug.intersect(pack).Volume() < 0.001, (label, "pack interference")
    for part in (cup, lid):
        assert len(part.Solids()) == 1 and part.isValid()
        bounds = part.BoundingBox()
        assert abs(bounds.xlen - WIDTH) < 0.001 and abs(bounds.ylen - DEPTH) < 0.001
    assert cup.intersect(lid).Volume() < 0.001
    c3_above_plate = c3_lid.intersect(box((70, 70, 50), (0, 0, 27)))
    assert c3_above_plate.cut(lid).Volume() < 0.001, "C3 servo mount modified"

    packaging = cq.Assembly(name="Rev D compact base study")
    add_all(packaging, contents + [("Cup study", cup, "#c2cbd1"), ("Lid with C3 mount", lid, "#d2dadd")])
    for model, filename in ((pcb, "pcb_envelope.step"), (packaging, "compact_base_study.step")):
        path = HERE / filename
        model.export(str(path))
        reimported = cq.importers.importStep(str(path)).val()
        assert reimported.isValid() and len(reimported.Solids()) == len(model.children), filename

    print(f"Cup footprint {WIDTH:g} x {DEPTH:g} mm. Valid solids and no modeled enclosure interference.")


if __name__ == "__main__":
    main()
