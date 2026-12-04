"""Six-body exact-cover audit for the squarefree rational degree-eight stratum.

This is a finite, exact (integer-only) audit for the planar six-body problem
(n = 6).  It excludes the *extremal* case with nine genuine collision
factor-nodes in the squarefree rational degree-eight stratum.  It does not
solve the remaining cases with at most eight collision nodes, repeated roots,
nonsimple orders, or elliptic normalization.

Mathematical model
------------------
On X = P^1, a real binary quartic with no real zero is a product of two
positive irreducible real quadratics.  In the squarefree stratum, regard each
quadratic as a factor-node.  Every one of the 15 labelled distances y_ij has
two distinct factor-nodes, so there are 30 edge--node incidences.

The two factors of y_0 are distinguished ``infinity nodes``.  The identity

    sum m_i m_j y_0/y_ij = U_0 != 0

forces each infinity node to contain at least one distance edge.  Every other
factor-node is a simple collision node.  The full planar force equations give
the following local rules after a holomorphic z,w lift (allowing a finite
ramified cover):

* a collision graph has no vertex of degree one, hence at least three edges.
* at a simple collision node, its collision graph cannot contain a vertex i
  with exactly two incident edges ij and ik while jk is absent.  After any
  common local ramification, the two distances have the same positive order
  h, so z_ab w_ab = r_ab^2 has order 2h on each edge.  Since r_jk is a unit,
  the two limiting null directions at i have opposite z,w orientations.  In
  one coordinate force equation, one inverse-cube term then has order -3h
  and the other has order -h; every other incident term is regular.  The
  order -3h term cannot cancel.  We use this only for the bare four-cycle
  below, where every cycle vertex has exactly two collision edges.

If there are nine collision nodes, the mandatory infinity incidence count
D >= 2 leaves two extremal incidence patterns:

* D=3 and nine collision triangles;
* D=2 and eight collision-triangle nodes plus one 4-cycle.

The program exhausts both possibilities.  In the first branch it checks the
positive-mass obstruction supplied by Chang--Chen, arXiv:2303.02853,
Sec. 9.2, Eq. (9.2):
at an isolated collision triangle {i,j,k}, with a_l = 1/sqrt(m_l) > 0, one of

    a_i = a_j + a_k,  a_j = a_i + a_k,  a_k = a_i + a_j

must hold.  In the second branch the simple open-wedge rule excludes the
mandatory 4-cycle before any mass relation is needed.  Consequently nine
collision nodes are impossible and N_collision <= 8 in this stratum.

Triangle covers are multisets of factor-nodes.  A repeated label such as two
copies of 136 means that two *distinct* quadratic factors have the same three
edge incidences; it is not a repeated root and is compatible with
squarefreeness.  It does force y_13, y_16, and y_36 to be proportional.  Such
repetitions occur in the formal D=2 covers, all of which are excluded by their
4-cycle.

All enumeration and verification below are exact; the script uses no floating
point or computer-algebra package.

Run:

    python audit_degree8_exact_cover.py
"""

from collections import Counter
from itertools import combinations, permutations


N_BODIES = 6
VERTICES = tuple(range(N_BODIES))
EDGES = tuple(combinations(VERTICES, 2))
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}
TRIANGLES = tuple(combinations(VERTICES, 3))
TRIANGLE_INDEX = {triangle: i for i, triangle in enumerate(TRIANGLES)}
TRIANGLE_EDGES = tuple(
    tuple(EDGE_INDEX[edge] for edge in combinations(triangle, 2))
    for triangle in TRIANGLES
)


def enumerate_nine_triangle_covers():
    """Return all unordered nine-triangle multisets with edge counts <= 2.

    Nine triangles contribute 27 incidences.  A result is retained precisely
    when its deficit from multiplicity two on K_6 is three incidences and can
    therefore be supplied by the two nonempty infinity nodes.
    """

    edge_counts = [0] * len(EDGES)
    covers = []

    def visit(first_triangle, depth, chosen):
        if depth == 9:
            deficit = tuple(2 - count for count in edge_counts)
            if (
                sum(deficit) == 3
                and all(value in (0, 1, 2) for value in deficit)
                and sum(value > 0 for value in deficit) >= 2
            ):
                covers.append((tuple(chosen), deficit))
            return

        # Nondecreasing indices make the triangle nodes an unordered multiset.
        for triangle_index in range(first_triangle, len(TRIANGLES)):
            incident = TRIANGLE_EDGES[triangle_index]
            if any(edge_counts[edge] == 2 for edge in incident):
                continue
            for edge in incident:
                edge_counts[edge] += 1
            chosen.append(triangle_index)
            visit(triangle_index, depth + 1, chosen)
            chosen.pop()
            for edge in incident:
                edge_counts[edge] -= 1

    visit(0, 0, [])
    return covers


def four_cycle_masks():
    """Return the 45 labelled four-cycle edge sets in K_6."""

    cycles = set()
    for vertices in combinations(VERTICES, 4):
        # K_4 has three unoriented Hamilton cycles.
        orders = (
            (vertices[0], vertices[1], vertices[2], vertices[3]),
            (vertices[0], vertices[1], vertices[3], vertices[2]),
            (vertices[0], vertices[2], vertices[1], vertices[3]),
        )
        for order in orders:
            cycles.add(tuple(sorted(
                EDGE_INDEX[tuple(sorted((order[k], order[(k + 1) % 4])))]
                for k in range(4)
            )))
    assert len(cycles) == 45
    return tuple(sorted(cycles))


def has_forbidden_simple_open_wedge(edge_indices):
    """Detect the support pattern excluded by the simple-wedge force rule.

    This function checks only the combinatorial hypothesis: some body has
    exactly two incident collision edges and the edge joining their other
    endpoints is absent.  The mathematical exclusion also uses that the node
    is simple, which is supplied here by the squarefree factor assumption.
    """

    edge_set = set(edge_indices)
    adjacency = {vertex: set() for vertex in VERTICES}
    for edge_index in edge_set:
        left, right = EDGES[edge_index]
        adjacency[left].add(right)
        adjacency[right].add(left)

    for vertex, neighbors in adjacency.items():
        if len(neighbors) != 2:
            continue
        left, right = sorted(neighbors)
        if EDGE_INDEX[(left, right)] not in edge_set:
            return True
    return False


def enumerate_c4_eight_triangle_covers():
    """Enumerate the formal D=2 branch: one C4 and eight triangle nodes."""

    covers = []
    for cycle in four_cycle_masks():
        edge_counts = [0] * len(EDGES)
        for edge in cycle:
            edge_counts[edge] = 1

        def visit(first_triangle, depth, chosen):
            if depth == 8:
                deficit = tuple(2 - count for count in edge_counts)
                if (
                    sum(deficit) == 2
                    and all(value in (0, 1, 2) for value in deficit)
                    and any(deficit)
                ):
                    covers.append((cycle, tuple(chosen), deficit))
                return

            for triangle_index in range(first_triangle, len(TRIANGLES)):
                incident = TRIANGLE_EDGES[triangle_index]
                if any(edge_counts[edge] == 2 for edge in incident):
                    continue
                for edge in incident:
                    edge_counts[edge] += 1
                chosen.append(triangle_index)
                visit(triangle_index, depth + 1, chosen)
                chosen.pop()
                for edge in incident:
                    edge_counts[edge] -= 1

        visit(0, 0, [])
    return covers


def deficit_edges(deficit):
    """Expand a deficit vector to its edge-index multiset."""

    return tuple(
        edge_index
        for edge_index, multiplicity in enumerate(deficit)
        for _ in range(multiplicity)
    )


def relabel_edge(edge_index, permutation):
    edge = EDGES[edge_index]
    image = tuple(sorted((permutation[edge[0]], permutation[edge[1]])))
    return EDGE_INDEX[image]


def relabel_triangle(triangle_index, permutation):
    triangle = TRIANGLES[triangle_index]
    image = tuple(sorted(permutation[vertex] for vertex in triangle))
    return TRIANGLE_INDEX[image]


def relabel_unpartitioned(configuration, permutation):
    cover, deficit = configuration
    return (
        tuple(sorted(relabel_triangle(t, permutation) for t in cover)),
        tuple(sorted(relabel_edge(e, permutation) for e in deficit)),
    )


def relabel_partitioned(configuration, permutation):
    """Relabel bodies; the two infinity nodes are unordered."""

    cover, infinity_nodes = configuration
    image_cover = tuple(
        sorted(relabel_triangle(t, permutation) for t in cover)
    )
    image_nodes = tuple(
        sorted(
            tuple(sorted(relabel_edge(e, permutation) for e in node))
            for node in infinity_nodes
        )
    )
    return image_cover, image_nodes


def relabel_c4_configuration(configuration, permutation):
    cycle, cover, deficit = configuration
    image_cycle = tuple(sorted(relabel_edge(e, permutation) for e in cycle))
    image_cover = tuple(
        sorted(relabel_triangle(t, permutation) for t in cover)
    )
    image_deficit = tuple(sorted(
        relabel_edge(e, permutation) for e in deficit
    ))
    return image_cycle, image_cover, image_deficit


def symmetry_orbits(configurations, action):
    """Compute S_6-orbits of a finite set of hashable configurations."""

    remaining = set(configurations)
    group = tuple(permutations(VERTICES))
    orbits = []
    while remaining:
        representative = min(remaining)
        orbit = {action(representative, permutation) for permutation in group}
        orbits.append(orbit)
        remaining.difference_update(orbit)
    return sorted(orbits, key=min)


def adjacency_from_pairs(vertices, pairs):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in pairs:
        adjacency[left].add(right)
        adjacency[right].add(left)
    return adjacency


def connected_component(adjacency, start):
    seen = {start}
    frontier = [start]
    while frontier:
        vertex = frontier.pop()
        for neighbor in adjacency[vertex]:
            if neighbor not in seen:
                seen.add(neighbor)
                frontier.append(neighbor)
    return seen


def verify_mass_obstruction(cover, deficit):
    """Verify the Eq. (9.2) obstruction for every possible largest a_i.

    The enumeration will show that the three deficit edges form a triangle.
    If a globally largest a_v lies outside it, the five collision triangles
    through v give an odd 5-cycle of equations a_x + a_y = a_v.  Hence all
    other a's equal a_v/2, and any triangle avoiding v is impossible.

    If v lies in the deficit triangle, its four equations form a length-four
    path on the other five vertices.  Values alternate x,y along the path.
    A triangle of parity pattern x,x,y requires y=2x, while x,y,y requires
    x=2y; the cover contains both patterns (or an immediately impossible
    all-x/all-y triangle).
    """

    expanded_deficit = deficit_edges(deficit)
    deficit_vertices = {
        vertex for edge_index in expanded_deficit for vertex in EDGES[edge_index]
    }
    assert len(expanded_deficit) == 3
    assert len(deficit_vertices) == 3
    assert {
        EDGE_INDEX[e] for e in combinations(sorted(deficit_vertices), 2)
    } == set(expanded_deficit)

    triangle_blocks = tuple(TRIANGLES[index] for index in cover)

    for maximum in VERTICES:
        through_maximum = [
            triangle for triangle in triangle_blocks if maximum in triangle
        ]
        pairs = [
            tuple(vertex for vertex in triangle if vertex != maximum)
            for triangle in through_maximum
        ]
        other_vertices = tuple(v for v in VERTICES if v != maximum)
        adjacency = adjacency_from_pairs(other_vertices, pairs)

        if maximum not in deficit_vertices:
            # A connected 2-regular graph on five vertices is an odd 5-cycle.
            assert len(through_maximum) == 5
            assert all(len(adjacency[v]) == 2 for v in other_vertices)
            assert len(connected_component(adjacency, other_vertices[0])) == 5
            assert any(maximum not in triangle for triangle in triangle_blocks)
            # Adjacent sums equal a_max around an odd cycle, so all five
            # values are a_max/2.  A remaining triangle then has three equal
            # values and cannot satisfy Eq. (9.2).
            continue

        # Here the pair graph is a path whose endpoints are the other two
        # vertices of the deficit triangle.
        assert len(through_maximum) == 4
        degrees = sorted(len(adjacency[v]) for v in other_vertices)
        assert degrees == [1, 1, 2, 2, 2]
        assert len(connected_component(adjacency, other_vertices[0])) == 5

        endpoint = next(v for v in other_vertices if len(adjacency[v]) == 1)
        parity = {endpoint: 0}
        frontier = [endpoint]
        while frontier:
            vertex = frontier.pop()
            for neighbor in adjacency[vertex]:
                if neighbor not in parity:
                    parity[neighbor] = 1 - parity[vertex]
                    frontier.append(neighbor)
        assert len(parity) == 5

        patterns = []
        for triangle in triangle_blocks:
            if maximum not in triangle:
                patterns.append(sum(parity[v] for v in triangle))

        # Pattern 0 or 3 means three equal values, already impossible.
        # Otherwise the presence of both mixed patterns gives y=2x and x=2y.
        assert 0 in patterns or 3 in patterns or {1, 2}.issubset(patterns)

    return True


def format_edge(edge_index):
    return "".join(str(vertex + 1) for vertex in EDGES[edge_index])


def format_triangle(triangle_index):
    return "".join(str(vertex + 1) for vertex in TRIANGLES[triangle_index])


def main():
    triangle_covers = enumerate_nine_triangle_covers()
    c4_covers = enumerate_c4_eight_triangle_covers()

    assert len(EDGES) == 15
    assert len(TRIANGLES) == 20
    assert len(triangle_covers) == 120
    assert all(len(set(cover)) == 9 for cover, _ in triangle_covers)

    deficit_profiles = Counter(
        tuple(sorted((x for x in deficit if x), reverse=True))
        for _, deficit in triangle_covers
    )
    assert deficit_profiles == {(1, 1, 1): 120}

    deficit_supports = {
        tuple(i for i, multiplicity in enumerate(deficit) if multiplicity)
        for _, deficit in triangle_covers
    }
    assert len(deficit_supports) == 20
    assert all(
        len({vertex for e in support for vertex in EDGES[e]}) == 3
        and {EDGE_INDEX[e] for e in combinations(
            sorted({vertex for f in support for vertex in EDGES[f]}), 2
        )} == set(support)
        for support in deficit_supports
    )

    unpartitioned = {
        (cover, tuple(i for i, x in enumerate(deficit) if x))
        for cover, deficit in triangle_covers
    }
    unpartitioned_orbits = symmetry_orbits(
        unpartitioned, relabel_unpartitioned
    )
    assert len(unpartitioned_orbits) == 1
    assert len(unpartitioned_orbits[0]) == 120

    # A three-edge deficit must be divided 1+2 between the two nonempty
    # infinity nodes.  Swapping the two factors of y_0 is immaterial.
    partitioned = set()
    for cover, deficit in triangle_covers:
        support = tuple(i for i, x in enumerate(deficit) if x)
        for singleton in support:
            other = tuple(edge for edge in support if edge != singleton)
            infinity_nodes = tuple(sorted(((singleton,), other)))
            partitioned.add((cover, infinity_nodes))
    assert len(partitioned) == 360

    partitioned_orbits = symmetry_orbits(partitioned, relabel_partitioned)
    assert len(partitioned_orbits) == 1
    assert len(partitioned_orbits[0]) == 360

    for cover, deficit in triangle_covers:
        assert verify_mass_obstruction(cover, deficit)

    representative_cover, representative_nodes = min(partitioned)

    # Formal D=2 branch: the deficit is always multiplicity two on one edge.
    # This also follows without enumeration: every triangle and C4 contributes
    # even degree at each vertex, as does doubled K_6, so the two-edge deficit
    # multigraph has even degrees and must be one doubled edge.  That distance
    # section contains both factors of y_0 and is therefore proportional to
    # y_0.  Proportionality alone does not exclude the branch; the mandatory
    # simple C4 does.
    assert len(c4_covers) == 1440
    c4_deficit_profiles = Counter(
        tuple(sorted((x for x in deficit if x), reverse=True))
        for _, _, deficit in c4_covers
    )
    assert c4_deficit_profiles == {(2,): 1440}

    c4_configurations = {
        (cycle, cover, deficit_edges(deficit))
        for cycle, cover, deficit in c4_covers
    }
    c4_orbits = symmetry_orbits(
        c4_configurations, relabel_c4_configuration
    )
    assert len(c4_orbits) == 5
    assert sorted(
        len(orbit) for orbit in c4_orbits
    ) == [90, 90, 180, 360, 720]

    # Repeated triangle labels denote distinct factor-nodes with identical
    # supports, not repeated roots.  Record their exact distribution.  If a
    # triangle label occurs twice, its three distance sections use the same
    # two factor-nodes and are therefore proportional.
    triangle_multiplicity_profiles = Counter(
        tuple(sorted(Counter(cover).values(), reverse=True))
        for _, cover, _ in c4_covers
    )
    assert triangle_multiplicity_profiles == {
        (1, 1, 1, 1, 1, 1, 1, 1): 990,
        (2, 1, 1, 1, 1, 1, 1): 360,
        (2, 2, 1, 1, 1, 1): 90,
    }

    # Every formal C4 support has four degree-two open wedges.  The
    # squarefree assumption makes the corresponding collision node simple,
    # so the local force argument in the module docstring excludes it.
    cycles = four_cycle_masks()
    assert all(has_forbidden_simple_open_wedge(cycle) for cycle in cycles)
    assert all(
        has_forbidden_simple_open_wedge(cycle)
        for cycle, _, _ in c4_covers
    )

    print("Six-body squarefree rational degree-eight exact-cover audit")
    print("============================================================")
    print("n = 6")
    print("15 distance edges x 2 factors = 30 incidences")
    print("2 mandatory nonempty infinity nodes")
    print("collision-node local size: >= 3")
    print()
    print("N_collision = 9, branch A: D = 3 and nine triangles")
    print(f"  labelled unordered triangle covers: {len(triangle_covers)}")
    print(f"  deficit supports: {len(deficit_supports)} (all are triangles)")
    print("  covers up to body relabelling: 1 orbit")
    print(f"  nonempty 1+2 infinity splits: {len(partitioned)}")
    print(
        "  split configurations modulo body relabelling "
        "and infinity swap: 1 orbit"
    )
    print()
    print("One representative:")
    print("  collision triangles:", " ".join(
        format_triangle(t) for t in representative_cover
    ))
    print("  infinity nodes:", " | ".join(
        "{" + ",".join(format_edge(e) for e in node) + "}"
        for node in representative_nodes
    ))
    print()
    print("Chang--Chen Eq. (9.2) positive-mass test:")
    print("  all 120 covers obstructed exactly")
    print()
    print(
        "N_collision = 9, branch B: D = 2, "
        "one C4, eight triangle nodes"
    )
    print(f"  labelled unordered covers: {len(c4_covers)}")
    print("  body-relabeling orbits: 5")
    print("  every deficit is twice the same edge")
    print("  hence one distance section is proportional to y_0")
    print()
    print("Triangle-node multiplicities in the formal C4 covers:")
    print("  990 covers: eight distinct triangle supports")
    print("  360 covers: one support occurs at two distinct factor-nodes")
    print("   90 covers: two supports each occur at two distinct factor-nodes")
    print("  repeated supports are squarefree but force proportional sections")
    print()
    print("Simple open-wedge force test:")
    print(
        "  every C4 vertex has exactly two collision edges "
        "and an absent diagonal"
    )
    print("  all 1,440 formal C4 covers are excluded")
    print()
    print("Conclusion:")
    print("  the D=3 all-triangle branch is eliminated")
    print("  the D=2 C4 branch is eliminated")
    print(
        "  therefore N_collision <= 8 in this squarefree "
        "rational n=6 stratum"
    )
    print("Cases with <= 8 nodes and nonsquarefree/elliptic strata remain open.")


if __name__ == "__main__":
    main()
