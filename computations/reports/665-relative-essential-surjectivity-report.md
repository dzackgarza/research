# research-665: relative essential surjectivity -- what was done, and why it is not decided

Run `4dd78d22`, work unit `research-665-relative-essential-surjectivity`. This record is the honest
outcome of the attempt: **no determination of essential surjectivity was reached**, neither a proof
nor a counterexample. What was produced is a reduction of the question to a classical minimality
statement together with the precise shape a counterexample must have. **That reduction is recorded
only in this file, not on the page**: while it was being landed, a concurrent sibling commit
(`e5f19c8918`, "Finish the book prose audit and preserve the latest upstream writing", whose parents
include my `d4e33b39f9`) rewrote `direct-coble-geometry.md`, deleting the statement blocks of
`thm:atlas-inputs-for-the-presented-locus` and `thm:all-isomorphism-target` and citing their labels
from a summary instead. Re-applying the remark there would have meant choosing between that
rewrite and the theorems it removed, which is not mine to decide, so the page edit was withdrawn and
the run is blocked as a **dependency**: on the mathematical input below, and on a decision about
which version of the page stands.

## What is established

1. The intrinsic object to compare with the presented model is $Y=X^\sharp/\langle j\rangle$ with the
   branch divisor of that quotient. In the presented model $j$ is the deck involution of the del
   Pezzo cover while $\iota$ is the Coble deck involution (`thm:presented-tuple-automorphism-sheaf(2)`);
   this had to be identified before any comparison, since the tuple's other involution does not play
   that role.
2. $\pi:X^\sharp\to Y$ exists as a morphism **over the base**: $j\iota=\iota j$ gives $j(E)=E$, so $j$
   passes to $X^\sharp$ and commutes with $c$; $j^*h=h$ with $q^*$ injectivity gives $j^*A=A$; the
   quotient by the finite group is the invariant-ring construction of `lem:involution-stack(2)` and is
   flat projective of finite presentation by the Reynolds-operator argument, hence not merely
   fibre-by-fibre. This removes the relative-generation worry in the form the earlier draft posed it:
   no section-ring generation is needed for $\pi$; what is needed is the identification of $Y$.
3. With $K_{X^\sharp}=0$ and $\pi$ branched along $B$, one has $2K_Y=-B$ and $B^2=4K_Y^2$; the
   presented model has $Y=\mathbb P^1\times\mathbb P^1$, $B\in|\mathcal O(4,4)|$, $B^2=32$ and
   $K_Y^2=8$. Since $\mathrm{Bl}_k\mathbb P^2$ has $K^2=9-k$ and $\mathrm{Bl}_k(\mathbb P^1\times\mathbb P^1)$
   has $K^2=8-k$ with Picard ranks $k+1$ and $k+2$, a rational surface with $K^2=8$ and rank two is
   $\mathbb P^1\times\mathbb P^1$, and any tuple whose quotient has $K_Y^2\ne8$ has no presentation by
   the displayed family.

## Why this is not yet a determination

`def:resolved-coble-cover-tuple` constrains $X\to B$, the two involutions, the class $h_S$, the
contraction and the fixed divisor. It says nothing about $Y$ or $K_Y^2$. So a counterexample to
essential surjectivity exists **if and only if** some one-node tuple has a non-minimal
$\langle j\rangle$-quotient, and a proof exists **if and only if** the definition's clauses force
$K_Y^2=8$. Neither is available in the corpus: I found no existence construction for such a tuple,
and no argument forcing minimality. The two statements that might have been mistaken for it do not
apply -- geometric-point Torelli (`thm:direct-projective-essential-image`) is about the unmarked
target, and the accepted marked transfer is about the enriched target over marking covers; neither
constrains the second involution's quotient.

I did not manufacture either. Producing the existence construction (a one-node tuple with
$K_Y^2 \ne 8$) or the minimality proof is the missing input, and it is stated as such on the page and
in the run's block evidence.

## Checks

`python3 scripts/docs_check.py --source`: 45 findings, identical after sorting to a clean worktree at
`d4e33b39f9`, nothing on the touched page. The page edit that would have carried the reduction (`rmk:essential-surjectivity-reduced-to-minimality`,
plus the pointer in item 4 of `thm:atlas-inputs-for-the-presented-locus`) is **not** in this commit.
It renders cleanly on the pre-collision base `d4e33b39f9` as one ordered list of three items, and is
recoverable from commit `070df95c8b` if the coordinator wants it after the page question is settled.
