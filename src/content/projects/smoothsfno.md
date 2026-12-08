---
title: "Encouraging Locality Improves Generalization in Spherical Fourier Neural Operators"
order: 3
featured: true
headline: "Stays stable out of distribution: normalized error 1.2 vs. ~10<sup>8</sup> at 100 h"
description: "A smoothness penalty on SFNO spectral weights turns jagged, global learned kernels into local ones, and the model responds to its inputs like the physical solver."
video: "/media/sfno_rollout.mp4"
poster: "/media/sfno_rollout.jpg"
media_alt: "Animated shallow-water vorticity on an unseen flow: the solver, the locality-constrained SFNO, and the unconstrained SFNO, which blows up."
# slides_url: "https://isaaciwd.github.io/Group-Meeting-Talk-2026-11/"   # TODO: restore once the per-project decks are built
status: "Paper in preparation"
tags: ["neural operators", "generalization", "shallow water"]
---

<!-- DRAFT: wording taken from the resume. -->

Spherical Fourier neural operator (SFNO) layers are convolutions in disguise: their spectral weights define kernels on the sphere. A penalty on how much those weights vary across spherical-harmonic degree makes the kernels local.

- 94% of kernel power within 20° vs. 24% unconstrained.
- Two-step Jacobians hold 98.8% of sensitivity within 10° (solver 99.0%, unconstrained 83.7%).
- Stays stable out of distribution while unconstrained SFNOs diverge: normalized error at 100 h of 1.2 vs. ~10<sup>8</sup> on unseen flow regimes, and 5.6 vs. 149 on a Rossby–Haurwitz wave.
