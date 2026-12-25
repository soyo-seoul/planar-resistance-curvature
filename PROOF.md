# A minimum-order planar 1-tough graph without nonnegative resistance curvature

**soyo-seoul** · EE-007 · Research note, version 1.0.0

**Theorem.** Among finite simple connected planar graphs that are 1-tough and
admit no positive edge conductances making every vertex resistance curvature
nonnegative, the minimum number of vertices is **10**.

We use the convention that deleting any nonempty set U leaves at most |U|
components, including zero when all vertices are deleted. The upper bound has
a short proof. The lower bound is a finite computation up to isomorphism.

## Criterion

For positive conductances c, write R(e) for effective resistance between
the endpoints of edge e. Vertex curvature at v is
1 − (1/2) ∑_{e incident to v} c(e)R(e). Call a graph RN if all curvatures can
simultaneously be made nonnegative, and RP for strict positivity.

Let P be the convex hull of spanning-tree incidence vectors.
Write d_x(v) for the sum of coordinates incident to v.
By the spanning-tree characterization in [Garcia, Lemmas 2.2 and 2.3](https://arxiv.org/pdf/2609.23394),
RN is equivalent to existence of x in the relative interior of P with
d_x(v) ≤ 2 for every v. Strict inequalities give RP.

Here is also a derivation. Under the law on trees with probabilities
proportional to products of conductances, the edge marginals equal c(e)R(e).
Indeed the weighted matrix-tree theorem identifies the partition function
with the determinant of the reduced Laplacian. Differentiating its logarithm
in log c(e) gives both the marginal and c(e) times the quadratic form of
the inverse reduced Laplacian on the reduced incidence vector, as claimed.
All trees have positive probability. Conversely, for y in the relative
interior of P, minimize

    log ∑_T exp(θ · (1_T − y))

on the linear span of the differences of tree vectors. In positive dimension,
a relative ball of radius r > 0 about y is in P, so the objective is at least
r times the norm of θ by maximizing over T. A minimum exists. The gradient
belongs to the same span, so at the minimum it vanishes. Thus the expected
tree vector for conductances exp(θ) is y. The singleton case is immediate.

Consequently any average of trees with every mean degree strictly below 2
suffices. Mix in a sufficiently small positive fraction of the uniform average
of all spanning trees to reach the relative interior while preserving strictness.

## Upper bound

Use poles N and S, a four-cycle of rim vertices a_i, and vertices m_i
for i modulo four. Add N–m_i, m_i–a_i and S–a_i for each i.
This subdivides the four edges at N in an octahedron, preserving planarity.

Delete a nonempty U and let j count deleted rim vertices.

* If both poles survive, every surviving vertex reaches a pole. Separation
  of the poles requires hitting each of four internally disjoint paths.
* If only N survives among the poles, every component away from N contains
  a surviving a_i with m_i deleted. The number of components is at most
  one plus the number of deleted m_i, hence at most |U|.
* If only S survives, each component away from S is an isolated m_i
  whose a_i was deleted. There are at most 1 + j components.
* If neither survives, the remaining rim has at most two components and
  there are at most j isolated m_i, giving at most 2 + j components.

For non-RN we give the degree count underlying
[Agrahari et al., Proposition 15](https://arxiv.org/pdf/2607.13169v3).
Suppose x witnesses RN. The four coordinates x(m_i a_i) are each strictly
less than 1 because these edges lie on cycles and some spanning tree omits
each one. Yet counting incidences and using x(E) = 9 gives

    18 − ∑_i x(m_i a_i) = 2d_x(N) + d_x(S) + ∑_i d_x(a_i) ≤ 14.

This forces their sum to be at least four, a contradiction.

## Lower bound

Orders one and two are RN directly. For orders three through nine use the
[McKay connected planar graph catalogue](https://users.cecs.anu.edu.au/~bdm/data/graphs.html).
We also regenerated all connected simple graphs via nauty-geng -c,
filtered by nauty-planarg and compared the sorted canonical labels from
nauty-labelg for both inputs, checking that no canonical label repeats.

|Order|Connected planar|Hamiltonian|Tree certificates|Fails toughness|
|---:|---:|---:|---:|---:|
|3|2|1|0|1|
|4|6|3|0|3|
|5|20|7|0|13|
|6|99|36|0|63|
|7|646|221|4|421|
|8|5974|2184|40|3750|
|9|71885|26985|722|44178|
|Total|78632|29437|766|48429|

A leaf rules out toughness by deleting its neighbor. Otherwise test for a
Hamiltonian cycle by extending a simple path from vertex zero in every
possible way until it closes through all vertices or the search is exhausted.
Deleting each cycle edge in turn gives n trees with mean degree 2 − 2/n.

For the 766 other qualifying graphs the archive gives a multiset of trees
per graph6 string. Vertices are zero-based. Each edge must exist in the
graph, each union must join distinct components, and each tree must have
n−1 edges. With t trees, every total vertex degree must be strictly less
than 2t. These integer tests certify RP by the criterion above.

For all remaining graphs the verifier requires an explicit failing cut.
It checks all relevant nonempty subset sizes k with 2k < n, since otherwise
n−k ≤ k. The same search confirms toughness for the 766 certificate rows.
Thus every qualifying graph below order ten is RP, completing the argument.

## Scope

[Devriendt, Question 6.9](https://link.springer.com/article/10.1007/s00026-025-00774-x)
asks for a wider planar classification. The order-nine example in
[Agrahari et al., Appendix A, Example 22](https://arxiv.org/pdf/2607.13169v3)
subdivides K5 and is nonplanar. This note settles only the stated minimum
by computation. It makes no claim of uniqueness, publication priority,
peer review or proof-assistant verification.
