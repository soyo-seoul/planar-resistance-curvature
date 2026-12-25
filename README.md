# Minimum order of a planar 1-tough non-RN graph

**[soyo-seoul](https://github.com/soyo-seoul)** · EE-007 · v1.0.0

**The minimum is 10.** Subdivide the four edges incident to one pole of an
octahedron once each. The resulting graph is 1-tough, yet every positive
choice of conductances gives negative resistance curvature at some vertex.
Below order ten, every simple connected planar 1-tough graph even admits
strictly positive curvature at every vertex.

[Read the proof and full count table](PROOF.md) · [Credit and verification record](CREDIT.md)

## Reproduce

Run in the repository root with Python 3.10 or later, standard library only.
Tested with CPython 3.13.14. Keep assertions enabled.

~~~sh
python verify.py
~~~

The first run fetches seven [McKay data files](https://users.cecs.anu.edu.au/~bdm/data/graphs.html)
over HTTPS. To work offline supply the headerless files planar_conn.N.g6
as pN.g6 for N from 3 through 9. SHA-256 checks apply in both modes.
The last line should be PASS. The last ten numeric lines show deletion
size, number of subsets, and maximum remaining component count for the witness.

|Outcome|Graphs|
|---|---:|
|Hamiltonian|29,437|
|Additional graphs certified by 9,299 trees in 766 multisets|766|
|Fail 1-toughness|48,429|
|Total|78,632|

### Additional checks

~~~sh
python rebuild.py
bash regenerate.sh
~~~

The first command rediscovers the certificates without using the stored
trees in the search. A change in random shuffling across Python versions
may change the lists. The integer verifier is decisive.
The second command compares the downloaded inputs to a fresh enumeration.
It requires Bash, standard Unix utilities and nauty-geng, nauty-planarg and
nauty-labelg on PATH (tested with Ubuntu nauty 2.9.3).
Run verify.py first to populate the input files.

## Citation

Please cite **[soyo-seoul](https://github.com/soyo-seoul)**, *A minimum-order planar 1-tough graph without
nonnegative resistance curvature*, EE-007, v1.0.0, [release](https://github.com/soyo-seoul/planar-resistance-curvature/releases/tag/v1.0.0), with the exact repository
URL and commit used. Please retain the underlying mathematical and data
references in the proof. See [CITATION.cff](CITATION.cff).
