---
title: "Encouraging Locality Improves Generalization in Spherical Fourier Neural Operators"
order: 3
featured: true
headline: "Stays stable out of distribution: normalized error 1.2 vs. ~10<sup>8</sup> at 100 h"
description: "A smoothness penalty on SFNO spectral weights turns jagged, global learned kernels into local ones, and the model responds to its inputs like the physical solver."
video: "/media/sfno_rollout.mp4"
poster: "/media/sfno_rollout.jpg"
media_alt: "Animated shallow-water vorticity on an unseen flow: the solver, the locality-constrained SFNO, and the unconstrained SFNO, which blows up."
slides_url: "/slides/smoothsfno/index.html"
status: "Paper in preparation"
tags: ["neural operators", "generalization", "shallow water"]
---

Most ML weather models, including Spherical Fourier Neural Operators (SFNOs) and transformers, connect every grid point to every other at each step. Physically, over one short time step a point only feels its neighbourhood. A global receptive field plus many parameters leaves room for shortcut learning: memorising correlations in the training data instead of learning the dynamics. The symptom is a model that does well in sample and then rings or blows up out of distribution, and a changing climate is an out-of-distribution problem.

## The idea

An SFNO layer transforms to spherical harmonics, multiplies each degree *l* by a learned weight, and transforms back. Multiplying in spectral space is convolving in grid space, so every layer is secretly a convolution with a kernel on the sphere, and the shape of that kernel is set entirely by how the weights vary with *l*.

As with Gibbs ringing in a Fourier series, weights that are jagged across *l* give a kernel with long-range oscillating side lobes, while smoothly varying weights concentrate the kernel near its source. So I penalise the curvature of the weights across degree (a one-dimensional second difference, with a single strength λ). Neighbouring wavenumbers are neighbouring length scales, so the physical response should vary smoothly between them. The penalty needs no architecture change and adds no inference cost.

## Setup

- Two arms identical except for the penalty: unconstrained (λ = 0) and smooth (λ = 10<sup>−5</sup>).
- A small SFNO (4 layers, width 32), with 8 random seeds per arm.
- Deliberately data-limited training on 50 random shallow-water trajectories, first one-step and then two-step autoregressive, with the same number of updates for both arms.
- An out-of-distribution test, the "vertical split", where one half of the sphere is raised: nothing like the training data.

## Results

**The kernels become local.** Each layer's kernel is its response to a point source. Within 20° of the source, the smooth kernels hold 94% of their energy against 24% for the unconstrained ones, consistently across all 8 seeds and insensitive to where the source sits.

<figure>
  <img src="/media/sfno/kernel_extent.png" alt="Cumulative kernel energy versus radius from a source at 30 degrees north: smooth kernels reach about 94 percent within 20 degrees, unconstrained kernels about 24 percent; thin lines show individual seeds." width="1120" height="880" loading="lazy" />
  <figcaption>Fraction of kernel energy within radius r of a source at 30°N. Thin lines are individual seeds.</figcaption>
</figure>

**The whole model responds like the physical solver.** The two-step Jacobian measures how much the output at a point depends on inputs a distance *r* away. Within 10°, the smooth model holds 98.8% of its sensitivity, the solver 99.0%, and the unconstrained model 83.7%, with about 8% of its sensitivity coming from more than 20° away.

<figure>
  <img src="/media/sfno/sensitivity.png" alt="Cumulative two-step input sensitivity versus distance for the solver, the smooth SFNO and the unconstrained SFNO; the smooth model tracks the solver closely." width="1280" height="880" loading="lazy" />
  <figcaption>Cumulative two-step input sensitivity versus distance.</figcaption>
</figure>

**It stays stable out of distribution.** On the vertical split, the unconstrained models' mean error exceeds 1 after about a day and the median seed reaches about 10<sup>8</sup> by 100 h. The smooth models stay below 0.4 through 50 h and reach about 1.2 at 100 h, and over the first 10 h even the worst smooth seed beats the best unconstrained one. On a Rossby–Haurwitz wave, the error at 100 h is 5.6 against 149.

<figure>
  <img src="/media/sfno/ood_rmse.png" alt="Normalized RMSE versus lead time on the vertical-split initial condition: over the first 50 hours, unconstrained SFNOs pass 1 within about a day while smooth SFNOs stay below 0.4; shading shows the range over 8 seeds." width="1280" height="880" loading="lazy" />
  <figcaption>Vertical split, first 50 h: normalized RMSE versus lead time, mean and min–max over 8 seeds.</figcaption>
</figure>

## Toward climate models

I have since retrained and fine-tuned the ACE2 climate-model emulator on ERA5 with the same constraint. Its kernels carry about 100× less energy beyond 90°, and its spurious far-field responses to localized perturbations are 2–15× weaker. More work is needed to show that this locality gives ACE2 more accurate physics.
