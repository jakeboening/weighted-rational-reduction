"""Writes <directory name>.msh (gmsh 2.2 ASCII) for the openCFS harmonic sweep tests (the mesh of
ExportLinSysPiezoRingWaterAxi).

Generic textbook geometry, SI units (m), axisymmetric (x = r, y = z):

  water     r in [0, 10] mm, z in [0, 10] mm      1 mm quads (half-space truncated by absorbing edges)
  pzt       r in [2, 5] mm,  z in [-1, 0] mm      1 mm x 0.5 mm quads, shares its top nodes with the water
  backing   r in [2, 5] mm,  z in [-3, -1] mm     1.5 mm x 1 mm quads, NOT node-matched to the pzt bottom
                                                  (joined by a mortar interface)

The water bottom outside the ring (r < 2 mm and r > 5 mm) is a rigid baffle (natural boundary condition).

Physical groups:
  water, pzt, backing           volume regions
  water_top, water_outer        absorbing edges (plane-wave impedance rho c)
  water_pzt                     fluid-structure interface (ring top, water side)
  pzt_top, pzt_bottom           electrodes (1 V / ground)
  joint_pzt, joint_backing      the two sides of the mortar interface
  backing_bottom                clamped edge
  water_axis                    r = 0 line of the water (result output)

Public benchmark derivative of the Testsuite generator at the reviewed revision.
The subdivision count is multiplied uniformly; the mortar interface stays nonmatching.
Run: python3 make_ring.py ring.msh --refinement 8
"""
from pathlib import Path

MM = 1e-3


def linspace(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def generate(path, refinement=1):
    if not isinstance(refinement, int) or refinement < 1:
        raise ValueError("positive integer refinement required")
    def linspace(a, b, n):
        return [a + (b-a)*i/(n*refinement) for i in range(n*refinement+1)]
    nodes = []          # (x, y)
    elements = []       # (gmsh type, physical tag, [node ids])
    names = {}          # name -> (dim, tag)

    def tag(name, dim):
        if name not in names:
            names[name] = (dim, len(names) + 1)
        return names[name][1]

    def grid(rs, zs):
        ids = [[0] * len(rs) for _ in zs]
        for j, z in enumerate(zs):
            for i, r in enumerate(rs):
                nodes.append((r, z))
                ids[j][i] = len(nodes)
        return ids

    def quads(ids, region):
        t = tag(region, 2)
        for j in range(len(ids) - 1):
            for i in range(len(ids[0]) - 1):
                elements.append((3, t, [ids[j][i], ids[j][i + 1], ids[j + 1][i + 1], ids[j + 1][i]]))

    def lines(node_ids, name):
        t = tag(name, 1)
        for a, b in zip(node_ids[:-1], node_ids[1:]):
            elements.append((1, t, [a, b]))

    # water: 10 x 10 elements of 1 mm
    wr = linspace(0.0, 10 * MM, 10)
    wz = linspace(0.0, 10 * MM, 10)
    water = grid(wr, wz)
    quads(water, 'water')

    # pzt ring: r 2..5 mm (3 elements), z -1..0 mm (2 elements); its top row is the water's bottom row
    pr = linspace(2 * MM, 5 * MM, 3)
    pz = linspace(-1 * MM, 0.0, 2)
    pzt = [[0] * len(pr) for _ in pz]
    for j, z in enumerate(pz[:-1]):
        for i, r in enumerate(pr):
            nodes.append((r, z))
            pzt[j][i] = len(nodes)
    pzt[-1] = [water[0][2*refinement + i] for i in range(len(pr))]
    quads(pzt, 'pzt')

    # backing ring: r 2..5 mm (2 elements), z -3..-1 mm (2 elements), own nodes on the joint
    br = linspace(2 * MM, 5 * MM, 2)
    bz = linspace(-3 * MM, -1 * MM, 2)
    backing = grid(br, bz)
    quads(backing, 'backing')

    # edges
    lines(water[-1], 'water_top')
    lines([row[-1] for row in water], 'water_outer')
    lines(pzt[-1], 'water_pzt')
    lines(pzt[-1], 'pzt_top')
    lines(pzt[0], 'pzt_bottom')
    lines(pzt[0], 'joint_pzt')
    lines(backing[-1], 'joint_backing')
    lines(backing[0], 'backing_bottom')
    lines([row[0] for row in water], 'water_axis')

    out = ['$MeshFormat', '2.2 0 8', '$EndMeshFormat', '$PhysicalNames', str(len(names))]
    out += [f'{d} {t} "{n}"' for n, (d, t) in names.items()]
    out += ['$EndPhysicalNames', '$Nodes', str(len(nodes))]
    out += [f'{k} {x:.9g} {y:.9g} 0' for k, (x, y) in enumerate(nodes, 1)]
    out += ['$EndNodes', '$Elements', str(len(elements))]
    out += [f'{k} {typ} 2 {t} {t} ' + ' '.join(map(str, ns)) for k, (typ, t, ns) in enumerate(elements, 1)]
    out += ['$EndElements']
    path = Path(path)
    path.write_text('\n'.join(out) + '\n')
    print(f'wrote {path.name}: {len(nodes)} nodes, {len(elements)} elements')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--refinement", type=int, default=1)
    args = parser.parse_args()
    generate(args.output, args.refinement)
