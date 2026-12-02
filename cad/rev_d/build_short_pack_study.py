"""Check a shorter battery against the Rev D board and existing servo mount."""

import argparse

import cadquery as cq

from build_packaging_study import BOARD_POSITION, BOARD_SCREWS, FLOOR, HERE, WALL, add_all, box, cylinder, rounded_base


WIDTH, DEPTH = 54, 58
BOARD_SHIFT = cq.Vector(0, 2, 0)
FASTENERS = [(-22.5, -21, 6.8), (23.6, 23.5, 4.8)]
LID_SLIDE = 2.4


def add_lid_retention(cup, lid):
    hooks = []
    for x in (-13.2, 13.2):
        # Side posts and short gussets support the rear bridge when printed
        # floor-down. The 7.6 mm opening accepts the lid hook without flexing.
        ledge = box((11.2, 2.8, 1.05), (x, 27.05, -0.525))
        cup = cup.fuse(ledge)
        for side in (-1, 1):
            post_x = x + side * 4.6
            post = box((1.6, 1.7, 10.5), (post_x, 27.4, -5.3))
            ramp = (cq.Workplane("YZ", origin=(post_x - 0.8, 0, 0))
                    .polyline([(25.65, -0.95), (26.65, -1.95), (27.2, -1.95), (27.2, -0.95)])
                    .close().extrude(1.6).val())
            cup = cup.fuse(post, ramp)

        stem = box((7, 1.45, 2.4), (x, 24.525, -1))
        foot = box((7, 2.85, 0.9), (x, 26.125, -1.75))
        hook = stem.fuse(foot)
        assert foot.translate((0, 0, 0.6)).intersect(ledge).Volume() > 1, "hook lacks engagement"
        hooks.append(hook)

    guides = [box((1.15, 6, 2.4), (x, y, -1))
              for x in (-24.95, 24.95) for y in (-11.5, 0)]
    board_keepers = [cylinder(x, y, -7.7, 3.0, 7.9)
                     for x, y in ((14.8, -20.5), (-13.6, -1.4))]
    features = hooks + guides + board_keepers
    lid = lid.fuse(*features).clean()
    pad = box((24, 9, 1.9), (-1.4, 16.2, -0.95))
    return cup.clean(), lid, cq.Compound.makeCompound(features + [pad]), pad


def main(one_fastener):
    baseline = cq.Assembly.importStep(str(HERE / "compact_base_study.step"))
    shapes = {
        name.rsplit("/", 1)[-1]: (shape.moved(location), color)
        for shape, name, location, color in baseline
    }
    source_lid, _ = shapes.pop("Lid with C3 mount")
    shapes.pop("Cup study")
    shapes.pop("500 mAh reference pack envelope")
    board = [(name, shape.translate(BOARD_SHIFT), color) for name, (shape, color) in shapes.items()]

    front = -DEPTH / 2 + WALL / 2
    outer = rounded_base(WIDTH, DEPTH, 12, -12, 5).edges("<Z").fillet(1).val()
    cavity = rounded_base(WIDTH - 2 * WALL, DEPTH - 2 * WALL, -FLOOR + 1, FLOOR, 5 - WALL).val()
    cup = outer.cut(cavity)
    for x, z, width, height in ((-10, -6.3, 10, 4.3), (9, -6.5, 7, 2.5), (0, -7, 2.8, 2.6)):
        cup = cup.cut(box((width, 4, height), (x, front, z)))

    battery = box((44, 20, 8), (-1.4, 16.2, FLOOR + 4))
    # Leave the right-hand end open near the middle of the pack for the lead.
    for size, (x, y) in [((29, 1, 1.4), (-3, 5.25)), ((29, 1, 1.4), (-3, 26.95)),
                         ((1.1, 7, 1.4), (-24.35, 16.2)), ((1, 3, 1.4), (21.65, 9.4))]:
        cup = cup.fuse(box(size, (x, y, -9.8)))

    for x, local_y in BOARD_SCREWS:
        y = local_y + BOARD_POSITION.y + BOARD_SHIFT.y
        cup = cup.fuse(cylinder(x, y, FLOOR - 0.1, 4, 0.9))
        if one_fastener:
            cup = cup.fuse(cylinder(x, y, FLOOR + 0.7, 1.9, 1.2))
        else:
            cup = cup.cut(cylinder(x, y, FLOOR - 0.9, 2, 1.9))

    mount = source_lid.intersect(box((38, 42, 50), (0, 0, 26.9)))
    lid = rounded_base(WIDTH, DEPTH, 2, 0, 5).val().fuse(mount)
    ties = [box((4.5, 3, 7.3), (-24.75, -21, -6.85)), box((3, 4.3, 7.3), (23.6, 25.65, -6.85))]
    fasteners = FASTENERS[:1] if one_fastener else FASTENERS
    for (x, y, diameter), tie in zip(fasteners, ties):
        cup = cup.fuse(cylinder(x, y, FLOOR - 0.1, diameter, -FLOOR + 0.1), tie)
        bore_diameter, bore_depth = (3.2, 4.8) if one_fastener else (2, 8.6)
        cup = cup.cut(cylinder(x, y, -bore_depth, bore_diameter, bore_depth + 0.1))
        lid = lid.cut(cylinder(x, y, -0.1, 2.4, 2.2))
        if one_fastener:
            # Ø4.8 at the top of the 2 mm lid for the ISO 10642 M2 head.
            # Extend the 90° cut just past the top face.
            countersink = cq.Solid.makeCone(1.2, 2.45, 1.25, cq.Vector(x, y, 0.8))
            lid = lid.cut(countersink)
    lid = lid.cut(box((7.5, 7, 2.3), (21, -6, 1))).clean()
    cup = cup.clean()

    contents = [(name, shape) for name, shape, _ in board] + [("Short battery envelope", battery)]
    if one_fastener:
        cup, lid, closing_features, pad = add_lid_retention(cup, lid)
        contents.append(("Battery keeper pad allowance", pad))
        moving = closing_features.intersect(box((60, 60, 8), (0, 0, -4))).clean()
        obstacles = [cup, battery] + [shape for _, shape, _ in board]
        # The upper lid plate remains above the rim through both motions.
        for offset in [(0, -LID_SLIDE, z * 0.4) for z in range(21)] + [(0, -y * 0.4, 0) for y in range(6)]:
            moved = moving.translate(offset)
            for obstacle in obstacles:
                assert moved.intersect(obstacle).Volume() < 0.001, ("lid closing clearance", offset)
    for name, shape in contents:
        assert shape.intersect(cup).Volume() < 0.001, (name, "cup interference")
        assert shape.intersect(lid).Volume() < 0.001, (name, "lid interference")
        if "mated plug" in name:
            # A nominal 5 mm straight withdrawal allowance toward the pack.
            bounds = shape.BoundingBox()
            center = bounds.center + cq.Vector(0, 2.5, 0)
            sweep = box((bounds.xlen, bounds.ylen + 5, bounds.zlen), center)
            for obstacle in (battery, cup, lid):
                assert sweep.intersect(obstacle).Volume() < 0.001, (name, "withdrawal interference")
    lead_lane = box((3.5, 10, 3.6), (23.05, 13.3, -7))
    for obstacle in (battery, cup, lid):
        assert lead_lane.intersect(obstacle).Volume() < 0.001, "side lead clearance"
    for part in (cup, lid):
        bounds = part.BoundingBox()
        assert part.isValid() and len(part.Solids()) == 1
        assert abs(bounds.xlen - WIDTH) < 0.001 and abs(bounds.ylen - DEPTH) < 0.001
    assert cup.intersect(lid).Volume() < 0.001
    assert cup.cut(outer).Volume() < 0.001
    assert mount.intersect(box((38, 42, 50), (0, 0, 27))).cut(lid).Volume() < 0.001

    study = cq.Assembly(name="Rev D short battery study" + (" with one lid fastener" if one_fastener else ""))
    for name, shape, color in board:
        study.add(shape, name=name, color=color)
    add_all(study, [("Battery envelope 44 x 20 x 8", battery, "#437bba"),
                    ("Cup study", cup, "#c2cbd1"), ("Lid with C3 mount", lid, "#d2dadd")])
    if one_fastener:
        add_all(study, [("Compliant battery pad allowance", pad, "#6d777d")])
    path = HERE / ("one_fastener_study.step" if one_fastener else "short_pack_study.step")
    study.export(str(path))
    imported = cq.importers.importStep(str(path)).val()
    assert imported.isValid() and len(imported.Solids()) == len(study.children)
    print(f"Verified {WIDTH} × {DEPTH} mm cup and 5 mm plug-withdrawal allowances against the CAD envelopes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--one-fastener", action="store_true", help="Export the lid with molded hooks and one screw")
    main(parser.parse_args().one_fastener)
