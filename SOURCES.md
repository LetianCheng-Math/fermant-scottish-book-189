# Sources and proof checks

Checked on 19 December 2026.

## Which question?

[Ulam's English text, LA-6832, printed page 54](https://www.osti.gov/servlets/purl/7218289#page=60) gives Problem 189 under the name A. F. Fermant, with a note that the original was in Russian. [The Banach archive index](https://kielich.amu.edu.pl/Stefan_Banach/e-scottish-book.html) lists the problem without a date. The [historical table](https://mathworld.wolfram.com/ScottishBookProblems.html) places it in the original collection of 1935–1941. We use the printed attribution and do not infer the date of this entry from adjacent entries.

See also [Mauldin, ed., second edition](https://doi.org/10.1007/978-3-319-22897-6), pp. 276–277. The commentary by L. V. Ahlfors records the question as apparently unresolved and distinguishes Landau's result on discs centred at zero. This is a historical status report.

The paper interprets the principal star as the largest star-shaped region carrying the distinguished regular inverse. The paths are the straight segments from zero in the value plane. Local inverses overlapping along a compact regular lift give regular lifts on a neighbourhood of the endpoint. They agree there by uniqueness of continuation along each perturbed segment. Conversely, a single inverse branch on a star-shaped domain containing zero gives all the required lifts by restriction. The same interpretation appears in the [Functor Foundation statement](https://github.com/Functor-Foundation/scottish-book/blob/3b3f0b51282389a4199d029e2d7769605f7503fe/FormalConjectures/ScottishBook/189.lean). That file ends in `sorry`.

## Related results

- [Kuramochi (1963), pp. 84–85](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/56040/JFSHIU_17_N3-4_084-095.pdf#page=2) treats specified exceptional directions for surfaces conformally equivalent to planar domains with null boundary. His theorem uses a discrete union of separated closed sets of measure zero. A countable dense set fails the separation requirement. Our construction controls the angular mesh as a function of radius and gives a simply connected surface of plane type.
- [Nadi (2026)](https://arxiv.org/abs/2609.29797) constructs an entire example with a positive-capacity subset of exceptional directions. The present examples have countably many exceptional directions. What matters here is how early enough of the rays are obstructed to exclude a large disc, even one far from zero.

## Search record and limits

The search covered the problem number and printed name, the possible spelling Bermant, the principal star, Gross's star theorem, Bloch discs and the Mittag-Leffler star. It included web searches, OpenAlex, Crossref and GitHub. Some API requests failed or were rate-limited. In particular, GitHub's global code search missed even the known Lean statement.

[Recorded revisions](literature/snapshots.csv) list 23 branches of 22 repositories. The [search pattern](literature/pattern.txt) was run with case-insensitive extended regular expressions against tracked text files using `git grep -I -i -l -E`. The Functor Foundation hits are the question and associated records. An unrelated match in solved-conjectures concerns a matrix in a graph problem. No matching text appeared in the MathNotSlop snapshot. Additional path searches of the GitHub trees for openai/math and facebookresearch/atlas-lean returned truncated trees and are excluded from these counts.

The search cannot exclude proofs under other terminology, in unindexed papers, in binary files, on other branches or in private work. Priority remains open.

## Checks on the argument

1. A fresh auxiliary plane has a single slit. Projecting another slit onto that plane has no effect there. On restricting to a finite radius the sheets that have yet to join are separate components. This is why the disc about the marked point has degree exactly one more than the number of tips already encountered.
2. The mesh is controlled before the number of steps is chosen by looking ahead only to the end of the ramp. The much finer mesh needed after that is installed in the middle intervals when they already have value zero. Each interval excluded from this subdivision is shorter than the final mesh bound.
3. The bank adjacent to the moving middle experiences precisely one drop. At the next insertion a primary interval of constant value separates it from the moving part. Later insertions cannot charge that bank again during the stage.
4. The primary energy is at most $2\pi/n$. Each step adds two sheets per initial gap. Their total energy up to level $S$ is at most $48A/L$. Above that level there are $A$ central intervals and two chains per interval. The estimate $42A/L$ includes the difference between the two profiles with unequal flat pieces.
5. For a fixed cutoff all active sheets join before the support ends. One compact disc of the exhaustion therefore contains the support. The functions used in later stages are new cutoffs on the same surface.
6. The finite construction has one end over infinity and gives a polynomial with simple finite critical points. The first application of Koebe's theorem takes place in the uniformising disc and the second in the polynomial source plane. The source restriction in the polynomial assertion matters. Allowing the entire source plane leaves an unbounded sector free of the finitely many critical directions.
7. In the approximation proof the scaling parameter is fixed before taking Taylor polynomials. Uniform boundedness of the values prevents the centres of the test discs from escaping to infinity. The normal family is taken on a common star-shaped set to retain the inverse germ at zero.

[The check script](check.py) integrates three parts of the ramp and the bounds in the central strip symbolically. It also checks the numerical constants with rational arithmetic and samples five pairs of unequal side profiles at all their breakpoints. These examples are illustrative and do not instantiate the enormous stages. The topological and analytic arguments require mathematical review.
