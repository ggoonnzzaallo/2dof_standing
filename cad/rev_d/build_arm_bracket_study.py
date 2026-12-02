"""Fit one centered screw and two printed locators to each PTK horn bracket."""

import cadquery as cq

from build_packaging_study import HERE


def convert_joint(main, bracket, seam, axis, across):
    """Replace the original mounting holes at the joint's split plane."""
    seam, axis, across = map(cq.Vector, (seam, axis, across))
    bracket_thickness = 5
    seat_depth = 2
    pilot_depth = 10

    def bore(offset, start, end, radius):
        origin = seam + across * offset + axis * start
        return cq.Solid.makeCylinder(radius, end - start, origin, axis)

    # Restore the original hole volumes before machining the new attachment.
    bracket = bracket.fuse(
        *(bore(offset, -bracket_thickness, 0, 1.97) for offset in (-2.5, 2.5))
    ).clean()
    main = main.fuse(
        *(bore(offset, 0, pilot_depth + 0.02, 1.53) for offset in (-2.5, 2.5))
    ).clean()
    for offset in (-2.5, 2.5):
        assert bracket.isInside(seam + across * offset - axis * 4.5)
        assert main.isInside(seam + across * offset + axis * 5)

    def locator(offset, width, height, start, end, radius):
        origin = seam + across * offset + axis * start
        plane = cq.Plane(origin=origin, xDir=across, normal=axis)
        return (
            cq.Workplane(plane).rect(width, height).extrude(end - start)
            .edges(cq.selectors.ParallelDirSelector(axis)).fillet(radius).val()
        )

    keys = [locator(offset, 1.55, 2.7, -0.05, 1.2, 0.35)
            for offset in (-2.95, 2.95)]
    pockets = [locator(offset, 1.85, 3.0, -0.05, 1.45, 0.50)
               for offset in (-2.95, 2.95)]

    bracket = bracket.fuse(*keys).cut(
        bore(0, -bracket_thickness - 0.1, 0.1, 1.25),
        bore(0, -bracket_thickness - 0.1, -bracket_thickness + seat_depth, 1.95),
    ).clean()
    main = main.cut(*pockets, bore(0, -0.1, pilot_depth, 1.0)).clean()

    for part in (bracket, main):
        assert part.isValid() and len(part.Solids()) == 1
    for step in (-2, -1, -0.5, -0.15, 0):
        assert bracket.translate(axis * step).intersect(main).Volume() < 1e-5
    assert bracket.intersect(bore(0, -5, 0, 1)).Volume() < 1e-5
    assert main.intersect(bore(0, 0, 7, 1)).Volume() < 1e-5
    for angle in (-6, 6):
        assert any(
            key.rotate(seam, seam + axis, angle).intersect(main).Volume() > 0.02
            for key in keys
        ), "locators must physically stop rotation about the mounting screw"

    return main, bracket


def main():
    arm = {"lower_servo", "upper_servo"}
    source = {}
    for shape, name, location, color in cq.Assembly.importStep(str(HERE.parent / "assembly.step")):
        name = name.rsplit("/", 1)[-1]
        if name in arm or name.startswith(("middle_link_", "top_link_")):
            source[name] = (shape.moved(location), color)

    for prefix, seam, axis, across in (
        ("middle_link", (-18.7, 0, 41.5), (1, 0, 0), (0, 1, 0)),
        ("top_link", (-2.35, -15.7, 78.5), (0, 1, 0), (1, 0, 0)),
    ):
        main_name, bracket_name = f"{prefix}_main_body", f"{prefix}_servo_horn_bracket"
        main_shape, main_color = source[main_name]
        bracket_shape, bracket_color = source[bracket_name]
        main_shape, bracket_shape = convert_joint(main_shape, bracket_shape, seam, axis, across)
        source[main_name] = (main_shape, main_color)
        source[bracket_name] = (bracket_shape, bracket_color)

    assembly = cq.Assembly.importStep(str(HERE / "one_fastener_study.step"))
    assembly.name = "Rev D PTK robot with single-screw horn brackets"
    for name, (shape, color) in source.items():
        assembly.add(shape, name=name, color=color)
    path = HERE / "single_screw_brackets.step"
    assembly.export(str(path))
    reimport = cq.Assembly.importStep(str(path))
    assert source.keys() <= {name.rsplit("/", 1)[-1] for _, name, _, _ in reimport}
    print("Verified both centered bores, locator insertion, and rotation stops.")


if __name__ == "__main__":
    main()
