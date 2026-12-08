---
title: "Compute-Efficient Probabilistic Weather Prediction with Dynamic Deformable Convolutions"
order: 1
featured: true
headline: "Beats the ECMWF IFS ensemble by 10–11% CRPS after ~1.2 A100-days of training"
description: "Sphere-aware dynamic convolutions keep the locality of a convolution and add the flow-dependence of attention, at roughly the cost of a convolution."
video: "/media/dcn_conv.mp4"
poster: "/media/dcn_conv.jpg"
media_alt: "Animation of a 3 by 3 dynamic deformable convolution kernel sliding across a weather front: its weights are generated from the local state and its taps move off the grid."
slides_url: "/slides/dcn/index.html"
status: "Paper in preparation"
tags: ["probabilistic forecasting", "ERA5", "convolutions"]
---


Convolutions are efficient and spatially structured, but their weights are fixed. Transformers adapt to the state of the atmosphere, but at a higher cost and with weaker spatial priors. I brought dynamic, deformable convolutions (DCNv4) from computer vision to weather forecasting and adapted them to the sphere to close that gap.

- A 510M-parameter icosahedral-mesh ensemble (MC dropout, CRPS training, rollout fine-tuning), trained on 1.5° ERA5.
- With only ~1.2 A100-days of training, it beats the ECMWF IFS ensemble by 10–11% and NVIDIA's Atlas-CRPS by ~5% in mean CRPS over 10-day forecasts.
- Extended to 0.25° by coupling the 1.5° model to a learned fine-scale path.
- Triton kernels and memory optimizations speed up training by 2.2–3.6×.

![Pareto front of CRPS skill over IFS ENS versus training compute: our icosahedral DCN U-Net reaches 11.1% at 1.2 A100-days, above and to the left of the published front.](/media/dcn_pareto.png)
