# Exact external-cap reconstruction correction proposal

Frozen: 2026-12-07T09:06:37.564364+00:00.

exact proposal authored and frozen; separate root nonauthor check required before insertion; no source mutation.

## Demonstrated error and dependency consequence

The stated equal-length numerical forgetful functor has the proved inverse s(y,0); the unqualified denial of numerical reconstruction is false.

The same sentence appears in public Toric v1 at source line 459 and in the already-closed corrected Toric v3 at line 469. The latter is a dependency correction discovered during paper88. The original paper5 closure history must remain intact; append this new correction and its independent review rather than rewriting the earlier history.

## Exact map and morphisms

The numerical forgetful map is $U:(X_v,D_h(s),c_e)\mapsto(X_v,q_e=c_e r_h(s)r_{h\prime}(s),r_l(s))$. The inverse is $R:(X_v,q_e,r_l)\mapsto(X_v,D_h(s(y,0)),c_e)$ with the displayed definitions of $y,c$. The existing Toric Theorem A proves existence, uniqueness and equivariance of $s(y,0)$. Canonical-core uniqueness then transports the entire caps under each conformal normalization map. Both functors retain the underlying component maps, which proves their inverse action on every Hom set. This is the exact relation used below.

The full source-aware derivation is frozen separately in EXTERNAL_CAP_NUMERICAL_DATA_ANALYSIS.md. The two replacement paragraphs preserve the following isotopy sentences and do not claim a new extension of the toric paper’s Proposition 5.2 beyond its stated scope.

## paper88

Base: `/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/88_2612.00005v3/source/grothendiecks_conformal_surgery_finite_cap_data_one_cut.tex`. SHA256 `1040da32f18a808ecf5101d212f8b530d6530137513028b92e68dfba03859f8f`. Old literal occurs exactly once.

Old literal:

```tex
In this equivalence, equality of full external disks as embedded domains is part of the data; Corollary~2.3 of that paper states the extra condition in numerical coordinates. Merely storing their radii does not produce that groupoid. Likewise, choosing the geodesic representative first gives a well-defined operation on isotopy classes, but it is a different operation from canonical capping of an arbitrary compatible analytic representative. Its Theorem~C separates them.
```

Replacement:

```tex
In this equivalence the external caps are full embedded domains. They can also be recorded by numerical coordinates together with the marked normalization and the paired tangent tensors. In the tangent frames of that paper, put
\[
 y_e=\log|q_e|,\qquad y_l=\log r_l,\qquad c_e=q_e/|q_e|.
\]
Write $s(y,d)$ for the squared-length part of the inverse in its Theorem~A, where $d_e=s_{e,+}-s_{e,-}$. Equal paired lengths impose $d=0$, so these numerical data in the theorem's admissible image recover $s(y,0)$ and hence every full canonical cap, with boundary length $2\pi\sqrt{s_h(y,0)}$, and every pairing $w_hw_{h'}=c_e$. A label-preserving conformal isomorphism of the marked normalizations respecting the numerical data transports these reconstructed caps and pairings to one another: uniqueness of the inverse and of the canonical cores, together with the theorem's equivariance under frame changes, gives this naturality. Keeping the same underlying component maps therefore makes forgetting and reconstruction inverse on morphisms as well as on objects. For prescribed external domains $D_l^*$, the additional equations are $D_l(s(y,0))=D_l^*$; Corollary~2.3 states the corresponding equations on the full toric product before $d=0$ is imposed. Likewise, choosing the geodesic representative first gives a well-defined operation on isotopy classes, but it is a different operation from canonical capping of an arbitrary compatible analytic representative. Its Theorem~C separates them.
```

## closed paper5 successor erratum

Base: `/workspace/scratch/c80dffcaa5c0/COMPLEXITY_JOINT/PART_A/AUDIT/papers/05_2612.00028v2/next_version/isotopic_cuts_canonical_tangent_tensors.tex`. SHA256 `c6a9b8cdf57b3893f563ff4071f13d37187c2d919e1aa6a988a178601e245870`. Old literal occurs exactly once.

Old literal:

```tex
Full external disks can also be retained, but their equality as embedded domains is then part of the data; Corollary~\ref{cor-toric-dimensions-disks} states the extra condition in numerical coordinates. Merely storing their radii does not produce that groupoid. Likewise, choosing the geodesic representative first gives a well-defined operation on isotopy classes, but it is a different operation from canonical capping of an arbitrary compatible analytic representative. Theorem~\ref{thm-toric-isotopy} separates them.
```

Replacement:

```tex
Full external disks can also be retained. On the equal-length toric source they are reconstructed from the marked normalization, paired tangent tensors and external radii. In the chosen tangent frames, put
\[
 y_e=\log|q_e|,\qquad y_l=\log r_l,\qquad c_e=q_e/|q_e|.
\]
Write $s(y,d)$ for the squared-length part of the inverse in Theorem~\ref{thm-toric-fibers}. Equal paired lengths impose $d=0$, so numerical data in its admissible image recover $s(y,0)$ and hence every full canonical cap, with boundary length $2\pi\sqrt{s_h(y,0)}$, and every pairing $w_hw_{h'}=c_e$. A label-preserving conformal isomorphism of the marked normalizations respecting these numerical data transports the reconstructed caps and pairings to one another, by uniqueness of the inverse and of the canonical cores and by equivariance under frame changes. Keeping the underlying component maps makes forgetting and reconstruction inverse on morphisms as well as on objects of these two presentations of the equal-length cap data. For prescribed external domains $D_l^*$ the additional equations are $D_l(s(y,0))=D_l^*$; Corollary~\ref{cor-toric-dimensions-disks} states the corresponding equations on the full toric product before $d=0$ is imposed. Likewise, choosing the geodesic representative first gives a well-defined operation on isotopy classes, but it is a different operation from canonical capping of an arbitrary compatible analytic representative. Theorem~\ref{thm-toric-isotopy} separates them.
```
