# The analytic-family gate in the energy reconstruction

**GPT-6 Astra Pro; 2 December 2026.** This note describes how the sole analytic-regularity gate left explicit in `ABC_independent_reconstruction.md` can be closed using standard parameter-dependent uniformization. It is not a claim to have rebuilt the Ahlfors–Bers theorem or the analytic local triviality of the universal Teichmüller family from first principles.

## The exact lemma needed

In a neighborhood of a fixed positive active length vector, the canonical cap maps on the fixed marked Riemann surface can be chosen real analytically in the parameters, with their normalized holomorphic maps and all spatial derivatives varying analytically on a fixed neighborhood of each seam after a moving-domain trivialization. The pushed-forward grafted conformal factor is differentiable at fixed points on each side of the moving seam, and its values and first spatial derivatives match along the seam. Inactive cusp coordinates vary differentiably with the parameter.

The energy proof then differentiates only the explicit cap and collar formulas and the Liouville equation in the core. It does not need a global analytic dependence statement in the topology of functions with a moving second-derivative jump.

## A proof route

1. Mondello's Theorem 5.4 gives a real-analytic inverse for the fixed conformal surface and varying positive lengths on the chosen finite stratum. Thus a local analytic family of marked hyperbolic cores is available in ordinary analytic Teichmüller/Fenchel–Nielsen coordinates.

2. Choose analytic boundary markings locally in parameter space. A fixed sufficiently narrow conformal collar coordinate \(s=\sigma+i\theta\), \(\theta\bmod2\pi\), has the metric

   \[
   x_i(t)\sec^2(\sqrt{x_i(t)}\,\sigma)|ds|^2
   \]

   on the core side and \(x_i(t)|ds|^2\) on the attached cylinder. The key point is that the **complex structure in this fixed collar coordinate is independent of the parameter on both sides**, even though the conformal metric factor is only \(C^{1,1}\) across the seam. Thus a local differentiable trivialization of the family can be required to preserve these collar coordinates. One can similarly preserve standard cusp coordinates on fixed punctured neighborhoods.

3. Extend the prescribed local collar/cusp trivializations to a smooth trivialization of the compact remainder, analytically in the finite-dimensional parameters. This is the usual local trivialization of a smooth analytic family of marked bordered surfaces; partitions of unity can be fixed in the spatial variable and do not spoil analytic dependence on the parameter. In that trivialization, the complex structures are represented by a smooth Beltrami family that is zero near every seam and in the far ends.

4. The parameter-dependent normalized Beltrami theorem gives analytic straightening maps. Since the family stays on the fixed marked conformal fiber, the target can be identified with the fixed marked \(X\), using the unique conformal map in the prescribed marking class. The parameter-dependent universal-curve trivialization supplies this identification. Restriction to every fixed collar is holomorphic, because its Beltrami coefficient is zero there. Cauchy estimates on a slightly wider collar then give analytic parameter dependence of all spatial derivatives on a narrower collar.

5. Restricting the straightening to the fixed disk end gives the embedded cap maps. Normalize the phase at the tangent frame; the derivative is nonzero, so the phase normalization and the log modulus are real analytic. Differentiating the pushed metric on either side is now legitimate. Values and first derivatives agree on the moving seam by the explicit grafted collar model. The same straightening argument gives differentiable holomorphic cusp coordinates; their local expansions produce the decay used in the audit.

This route removes the need to differentiate a Riemann map on an arbitrary independently moving analytic domain: the domain is fixed before uniformization and the seam neighborhood is conformally fixed. The remaining items to cite in a polished proof are the standard analytic local triviality/marked normalization and the parameter-dependent Beltrami theorem. Merely citing the bare topological homeomorphism part of inverse grafting would not justify these derivatives.

## Checked primary background

- Ahlfors, L., & Bers, L. (1960). Riemann's mapping theorem for variable metrics. *Annals of Mathematics, 72*(2), 385–404. https://doi.org/10.2307/1970141 . The introduction explicitly treats analytic, differentiable, and continuous dependence on real parameters. A primary PDF was returned by search at https://www.cimat.mx/~mmoreno/teaching/fall10/AhlforsBers.pdf ; a later direct opening failed, so this audit does not pretend to have opened every theorem in it.
- El Emam, C., & Sagman, N. (2025 version). *Holomorphic dependence for the Beltrami equation in Sobolev spaces*. arXiv:2410.06175v2. https://arxiv.org/abs/2410.06175 . The checked abstract states the upgrade from parameter-holomorphic \(W^{l,\infty}_{\rm loc}\) coefficients to parameter-holomorphic \(W^{l+1,p}_{\rm loc}\) canonical solutions. This is a more recent regularity reference if one chooses a Sobolev implementation rather than conformally fixed seam neighborhoods.
- Mondello, G. (2011). Riemann surfaces with boundary and natural triangulations of the Teichmüller space. *Journal of the European Mathematical Society, 13*(3), 635–684. https://doi.org/10.4171/JEMS/263 . Theorem 5.4, Remark 5.7, and §5.5.

**Status:** the energy and global arguments are complete once this standard local-family construction is accepted. I have displayed the construction and its required regularity, but I have not independently supplied every universal-family theorem used to implement it. The audit's scope should continue to state that distinction.
