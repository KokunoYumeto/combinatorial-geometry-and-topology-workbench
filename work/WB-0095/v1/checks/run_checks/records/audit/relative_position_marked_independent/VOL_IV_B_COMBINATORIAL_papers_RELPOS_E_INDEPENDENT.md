# Strict independent reconstruction of Main Theorem E

## Conclusion and exposure boundary

**The specified completed gluing has the asserted regular surface structure, four-corner links, cell counts, and genus.** The proof below reconstructs the boundary-event classification from the statement packet. It keeps the spatial bank of each ordinary move and the vertex–edge flag of each exceptional move; forgetting either datum would not establish the theorem.

This reconstruction was made by the GPT-6 Astra Pro / OpenAI / ChatGPT Pro agent root/convolution_final_referee on 2 December 2026. No separate reasoning-effort setting is exposed. It is an AI mathematical argument, not a human review or formal certification.

The only relative-position material read before this freeze was the authorized statement-only packet, SHA-256 **5808359ef3c709a33fe375db7ad86e77ceca4f90fa7ecf7ef3761ff2cd3beca5**, at:

audit/relative_position_authoring/VOL_IV_B_COMBINATORIAL_papers_RELPOS_A_F_STATEMENTS_ONLY.md

No candidate manuscript, proof, other referee's derivation, author handoff, or comparison audit was opened. The preceding independent marked-puncture report is my own work and is not needed for the surface construction here. I take D's regular extension-cell construction and its two displayed boundary identities as granted, as authorized. This report does not claim an independent reproof of D.

The original primary source used for the planar sweep is:

Sturmfels, B., & Ziegler, G. M. (1993). Extension spaces of oriented matroids. *Discrete & Computational Geometry, 10*, 23–45. https://doi.org/10.1007/BF02573961

The published PDF was read directly; its SHA-256 is **8c2a94707acb7ae4cc44fa427d22221c31ea4add988ae57e4e6ed30826321560**. Exact inputs are the oriented-program graph in Definition 3.4 and the following discussion, pp. 30–31; the strong-component characterization in Proposition 3.9, pp. 33–34; the minimal-program discussion, p. 39; and Corollary 4.5 with its proof, p. 40. The last proof excludes every minimally noneuclidean program of rank at most three. Thus every rank-three program is Euclidean, and its directed graph has no directed cycle. Lemma 4.1, p. 37, supplies the rank-two link description used to distinguish the near-parallel states. Source copies remain only in external/relative_position_marked_independent/.

## 1. Endpoint blocks and the boundary-ear lemma

Fix an ordinary position $D$ and cut along its new pseudoline. Work in the resulting disk with the old lines represented as proper arcs. At a contact retain the full packet, including every line through that old vertex. The two copies of a contact are opposite boundary packets. Away from contacts, the two endpoints of each old line are the two lifts of its crossing with the new line.

An ordinary event occupies a contiguous boundary block of old endpoints. For a resolution it is its contact packet. For an empty specialization fan it is the complete incoming packet at the fan vertex. There are no unrelated endpoints in a fan's base: an unrelated strand would have to enter its interior, contrary to the definition.

Distinct ordinary events have disjoint endpoint blocks. A strand endpoint cannot lead without an intervening vertex to two different fan vertices. A fan sharing an old line with an existing contact is excluded because specializing it would not give an ordinary position. Finally, there cannot be two distinct allowed fans at the same vertex. Two different complete incoming choices would together use both rays of at least one old line through that vertex. An old line outside that vertex's support exists by the non-pencil hypothesis; its intersection with this old line would lie on one of those two incoming rays, violating emptiness. The same argument covers the possibility that the intersection is a contact: then the proposed specialization is not ordinary in the first place. Hence the cyclic order of ordinary ports is unambiguous after shrinking each base block.

We use the following planar fact repeatedly.

**Boundary-ear lemma.** Let $i$ be an old arc, $P$ a boundary arc between its endpoints, and $U$ the subdisk bounded by $P$ and $i$. Suppose there is no contact packet off $i$ on $P$, no complete old chord in $U$, and every old-diagram component in $U$ is a strand from $P$ to $i$. If there is an old vertex in the interior of $U$, there is an allowed empty ordinary specialization fan with base in $P$ and vertex in the interior of $U$.

Here is a proof, including the complete-packet point. There is no contact off $i$ anywhere: such a contact would have one of its two packets on $P$. Therefore $D$ has no contacts, or has a single contact on $i$. In the latter case, the old lines through that contact other than $i$ are complete chords on the other side of $i$; the hypothesis excluding complete chords in $U$ removes them from its interior.

Orient each strand in $U$ from $P$ toward $i$. This is the orientation of the rank-three oriented matroid program with the new line as infinity and objective $i$, or its reverse according to the chosen side of $i$. A strand occurring in $U$ meets $i$ in the finite part, so its edges are directed, not level edges. The objective is not a coloop in this case: a coloop would make all remaining old lines and the new line a pencil, giving a contact off $i$. The rank-three Euclidean result just cited therefore implies that the finite directed graph of interior vertices has no directed cycle. Choose a source.

Every incoming strand segment at this source runs to $P$ with no intervening vertex. These incoming segments form an embedded star. All outgoing segments must reach $i$ without crossing that star: a crossing would be an intervening vertex on an incoming segment. Hence all outgoing rays leave into the one complementary region containing $i$. The incoming rays are consecutive around the source, and together with their boundary base they cut off a fan. Any unrelated strand inside that fan would have to leave through an incoming boundary strand or end at the source; the first is forbidden by the vertex-free incoming segments, and the second would put it in the full source packet. Thus the fan contains the complete incoming packet and nothing else.

Its support is disjoint from existing contacts, as observed above. Passing across this empty fan creates only its vertex contact and changes only that localization coordinate. It therefore gives an allowed ordinary event. This proves the lemma. In particular, the argument handles a source of multiplicity greater than two; it does not replace a full packet by two arbitrarily chosen extreme strands.

## 2. All exceptional events, and their unique gaps

An empty corridor can be swept to a sufficiently small normal displacement of its old arc $i$, because its interior consists solely of mutually noncrossing strands ending on $i$. No old vertex is crossed during this sweep. If there is a contact on $i$, the exposed-packet condition permits the same sweep while fixing that contact. Thus each corridor event is one of the following:

* $U_e^\epsilon$: a contact-free near-parallel position crossing $i$ in the old edge $e$;
* $S_v^\epsilon$: a one-contact near-parallel position at the old vertex $v$ on $i$.

Conversely, each sufficiently small such normal displacement gives the required empty corridor. The condition about no complete old chord is essential at a multiple contact: it picks the exposed side, rather than an interior strand of the packet.

These states are precisely the alternating vertices and edges of the rank-two extension circle in the link of the parallel polygon at $i$ (Sturmfels & Ziegler, 1993, Lemma 4.1, p. 37). There are $2n_i$ states of each kind. The two normal choices are distinct as unoriented ordinary positions: the old arrangement has a vertex off $i$, at which both refinements of one chosen oriented parallel extension have the same nonzero sign, so reorientation cannot identify them. Different states on this link are likewise distinct. The normal choices reverse after a circuit of the projective line $i$.

In a corridor at $U_e^\epsilon$, let $v,w$ be the two endpoints of $e$. The first old vertices encountered on $i$ from its two boundary endpoints are $v,w$. Each gives an empty full-packet fan facing the corridor. There are no other ordinary events between those fans on the corridor side: an interior vertex would contradict emptiness, and a different vertex on $i$ is blocked by the first vertex along the extreme strand $i$. Thus the corridor occupies exactly the gap between these two fan ports.

In a corridor at $S_v^\epsilon$, the two adjacent ordinary ports are the two resolutions of $v$. There is no interior vertex, and a specialization at another vertex of $i$ would be nonordinary. The corridor consequently occupies exactly this gap between the two resolution ports.

There is at most one corridor in any such ordinary-event gap. In the contact-free case, two different old arcs $i,j$ occupying the same gap would both contain its two fan vertices $v,w$. Since $v\ne w$ and two old pseudolines meet only once, this is impossible. In the one-contact case, the old arcs through the contact form a noncrossing stack in the cut disk. On either of the two arcs between the opposite packets, exactly one extreme old arc faces that gap without enclosing a complete old chord. Thus at most one old label is eligible there.

This proves both the single-gap assertion and the absence of consecutive exceptional sides after insertion. It also proves that all exceptional sides are paired exactly as stated: changing the normal sign pairs the same $e$ or the same $v$, and the endpoint records the unchanged old flag $(v,e)$.

## 3. Consecutive ordinary ports

We next show that two ordinary ports still adjacent after exceptional insertion have disjoint old supports and represent commuting changes.

First suppose two ordinary ports share an old line $i$. A resolution and a fan at a different vertex cannot do so, since the proposed specialization would have two contacts on $i$. Two different contacts cannot share $i$ either. Thus only two cases remain.

### 3.1. Two fans at different vertices on $i$

Their bases contain the two endpoints of $i$. Consider the side of $i$ facing the gap between them. There cannot be a contact off $i$, since one of its opposite packets would lie in this gap. The position is therefore contact-free. Every other old arc crosses $i$ once, so its component on this side is a strand from the boundary arc to $i$.

If that subdisk had an interior old vertex, the boundary-ear lemma would give another ordinary fan between the two given ports. Its block cannot overlap either given block, by Section 1. This contradicts adjacency. The subdisk is therefore an empty corridor.

For clarity, the given fan at either end does face this corridor with $i$ as its extreme strand. If one of its incoming old strands instead lay on the other side of $i$, choose an old line meeting $i$ at another vertex, which exists because $n_i\ge2$. Its intersection with that incoming strand must be on that other side, because the corridor side is empty. This would be an intervening vertex in the supposed fan. Hence the full fan lies on the corridor side. The exceptional interval for $i$ is inserted between these ports, so they are not adjacent in the completed cycle.

### 3.2. The two resolutions of one contact

If another contact existed, one of its two packets would lie between these ports. Thus the position has only this contact. Choose the extreme old arc facing the specified side between its packets. The old arcs through the contact lie on the other side, so there is no complete old chord in the chosen subdisk. All remaining components are strands to the chosen old arc. If there were an interior vertex, the boundary-ear lemma would supply an intervening ordinary fan. Otherwise there is an empty corridor, whose exceptional interval separates the two resolution ports.

Consequently **every adjacent ordinary pair in the completed boundary cycle has disjoint support**.

We also need to preserve adjacency while crossing a paired ordinary side. The following observation prevents a new opposite-bank port from being silently inserted into the corner.

**Opposite-block barrier.** A gap between two disjoint-support ordinary ports cannot contain the opposite endpoint block of either fan port.

For a fan, choose the extreme old strand facing that gap and consider the boundary half-arc from its endpoint to its opposite endpoint. If the position has a contact, its packet gives an intervening ordinary event. Otherwise apply the boundary-ear lemma on this side of the chosen old arc. If there is an interior vertex, it gives an intervening fan. If there is none, the corridor supplies the fan at the other end of the crossed old edge. That fan contains the opposite endpoint of the chosen strand. Its block cannot belong to the other proposed port, whose support is disjoint, and cannot cross either endpoint block. Thus it too lies in the proposed gap. Both alternatives contradict adjacency. For a resolution port, its opposite block already is the other resolution port and cannot lie in an event-free gap.

Now specialize or resolve one of two disjoint-support adjacent ordinary ports. The other change remains valid. For specializations, this can be checked geometrically by the two disjoint empty fans; equivalently, the rank-two localization tests on an old line see at most one of the two altered vertex coordinates. A resolution is the inverse local operation. The combined position is ordinary, because the two contact supports are disjoint; a parallel extension would have at least two distinct contacts on one old line.

Away from the changed packet and its opposite block, the move preserves every boundary endpoint and every event. Newly exposed fans that use a changed old strand can appear only at its other endpoint; on the present bank the old vertex itself is the first obstruction, or it remains a contact, in which case a second contact on that strand is excluded. The opposite-block barrier keeps all these changes outside the corner under consideration. Thus the two chosen ports remain adjacent on the same spatial bank in all four positions.

This proves the ordinary square rule, including the endpoint rule: the reflection swaps the two extreme names of the local packet, but follows the same intervening spatial bank. Two changes with disjoint support commute on that bank. After four side crossings the original corner, rather than merely its face label, is recovered.

There are enough ordinary ports for this discussion. A position with a contact has its two resolutions. For a contact-free position, choose any old arc and apply the ear lemma on both sides. A nonempty side gives a fan; an empty side gives the two distinct endpoint fans of its crossed old edge. Thus there are at least two ordinary ports. A two-port exceptional case is covered by the preceding shared-support analysis; no unclassified empty boundary cycle is used.

## 4. The complete corner classification

There are exactly two types.

| Corner type | Four incident position labels | Why the corner returns in four steps |
|---|---|---|
| Ordinary–ordinary | The four zero/nonzero choices at two disjoint old vertex supports | The two local changes commute, and the same spatial bank is preserved. |
| Ordinary–exceptional | $U_e^+,S_v^+,S_v^-,U_e^-$ for the old flag $(v,e)$ | Ordinary moves preserve the local normal bank; exceptional moves reverse the normal and preserve the endpoint flag. |

There is no exceptional–exceptional corner by Section 2. In the second row, the $+$ and $-$ labels can be chosen in a local normal trivialization at the flag; their global interchange around $i$ does not change this four-state calculation.

All four position labels in either row are distinct. In the ordinary row, the four localizations have different zero/nonzero data and a common nonzero coordinate outside the changed pair, so reorientation does not identify them. Such a common coordinate exists because the most specialized ordinary localization is nonloop. In the exceptional row, a contact distinguishes $S$ from $U$, and the two normal states are distinct points of the parallel polygon's link, as proved above.

The vertex orbit is exactly these four corners. The ordinary calculation returns to the same bank and endpoint choices; the exceptional calculation returns to the same flag. Thus it cannot continue to a different corner of the original face. In particular, no two corners of one polygon are identified.

Every side has a unique inverse. For ordinary sides it is the specified resolution/fan pair, and for exceptional sides it is the opposite-normal pair. Their endpoints have precisely the identifications just checked. A small link at any quotient vertex is therefore a four-cycle. Edge interiors have two half-disk neighborhoods, and face interiors have disk neighborhoods. The finite quotient is a compact surface without boundary.

No side is glued to another side of the same face: ordinary pairings change the contact number; exceptional pairings change to a distinct normal state. Together with the four distinct faces at each vertex, this shows that the entire boundary of each closed polygon embeds. Its interior was never identified, so every closed face embeds and the polygonal CW structure is regular.

## 5. Connectedness and nonorientability

Let $K$ be the ordinary cubical subcomplex of the extension complex in D. Adding the parallel disks to $K$ cannot join different components, because each attaching circle is connected. The complete extension complex is connected; hence so is $K$. Its face-incidence graph is connected, and its cover incidences are exactly ordinary resolutions and their inverse fans. That graph is contained in the adjacency graph of the polygons. Thus the completed surface is connected.

Fix an old line $i$. In the dual cell structure, the exceptional corners just classified form one rectangle for each old vertex–edge flag $(v,e)$ on $i$. Its vertices are

\[
 U_e^+,\quad S_v^+,\quad S_v^-,\quad U_e^-.
\]

The two ordinary sides of each rectangle run along the parallel polygon's link; the two exceptional sides identify opposite normal states at $e$ and $v$. The $2n_i$ rectangles glue cyclically. The normal sign changes after one circuit of $i$, so this rectangle strip is a Möbius band.

It is embedded: the link of the parallel polygon has distinct states; different flags share exactly their indicated state or side; the four-corner calculation introduces no further identifications within this strip. Therefore the closed surface contains a Möbius band and is nonorientable.

## 6. Counts and genus

There is one face for every ordinary unoriented position, so $f_2=F_M(1)$. A position with $j$ contacts contributes $2j$ resolution sides. Counting the inverse fan side as well gives $4F_M'(1)$ ordinary side incidences, hence $2F_M'(1)$ ordinary edges.

For old line $i$ there are $2n_i$ states of type $U$ and $2n_i$ of type $S$, each with one exceptional side for that line. Thus there are $4b$ exceptional side incidences and $2b$ exceptional edges. A position may be near-parallel to more than one old line; those are distinct labelled sides and are correctly counted separately.

Every vertex has four corners. The total number of corners equals the total number of side incidences. Hence

\[
 f_1=2F_M'(1)+2b,\qquad f_0=F_M'(1)+b,
\]

and

\[
 \chi(\mathcal X_2(M))=F_M(1)-F_M'(1)-b.
\]

Using the granted identities $F_M(-1)=1-n$ and $F_M'(-1)=b$, the coefficient of $c_j$ in $\chi-(1-n)$ is

\[
 (1-j)-j(-1)^{j-1}-(-1)^j
   =(1-j)\bigl(1-(-1)^j\bigr).
\]

It is zero for even $j$ and equals $-4k$ for $j=2k+1$. Therefore

\[
 \chi=1-n-4\sum_{k\ge1}k\,c_{2k+1}(M),\qquad
 h=2-\chi=n+1+4\sum_{k\ge1}k\,c_{2k+1}(M).
\]

The sum vanishes exactly when no position has three contacts. One direction is immediate from its nonnegative coefficients. For the other, any position with at least three contacts has an independent resolution to one with exactly three, by D's ordinary cube. For $n\le5$, disjoint contact supports of size at least two exclude three contacts.

Exact rational substitution of the statement packet's Main A coefficient formula gives the following checks; these are arithmetic checks of the displayed specializations, not a fresh proof of Main A:

| $n$ | Coefficients of $F_n$ in increasing degree | $h$ |
|---:|---|---:|
| 3 | 4, 6 | 4 |
| 4 | 12, 18, 3 | 5 |
| 5 | 31, 50, 15 | 6 |
| 6 | 74, 132, 57, 4 | 23 |
| 7 | 169, 336, 189, 28 | 120 |
| 8 | 376, 832, 576, 132, 5 | 537 |
| 9 | 823, 2016, 1656, 516, 45 | 2074 |
| 10 | 1782, 4800, 4560, 1800, 255, 6 | 7259 |

## 7. Adverse cases and exact limits

The proof explicitly includes the following cases that a generic drawing would miss.

* At a vertex of multiplicity greater than two, the source fan contains the full incoming packet. Discarding intermediate strands is invalid.
* In a one-contact corridor, only the extreme old arc facing the chosen packet side is eligible. An interior old arc encloses a complete chord and is excluded.
* A line with $n_i=2$ has two distinct old edges even though both have the same pair of endpoint vertices. In the $S_v$ endpoint rule those edges remain distinct labels. The four flag states and the Möbius strip remain valid.
* Several old lines can contribute exceptional sides to one ordinary face. Their labels and gaps remain distinct; they are not deduplicated by the face label.
* Two ordinary events with a shared old line are not presumed independent. The corridor argument inserts the missing exceptional port.
* Two disjoint ordinary supports alone do not suffice to justify a corner. The opposite-block barrier and the same-bank rule are needed to retain actual adjacency after each move.
* A side-paired polygon quotient would have cyclic vertex links in general, but their lengths could differ from four and faces could self-identify. The explicit four-state orbits are what establish the stronger regularity and counts here.
* No straight-line realizability was used. The only sweep input is the opened rank-three Euclidean theorem for oriented matroids.

No unresolved mathematical gate remains in this reconstruction of E. The next independent record establishes the geometric inclusion and remaining clauses of F from this corner classification. Candidate-proof comparison remains deferred until those records are frozen.
