---
title: "Observation-to-Observation Weather Forecasting"
order: 2
featured: true
headline: "Forecasts directly from 18 raw observation sources; trains in ~2 GPU-days"
description: "Encodes irregular satellite, radiosonde, aircraft, and surface observations onto a global mesh, steps the atmosphere forward, and predicts future observations at arbitrary locations."
video: "/media/obs2obs_gridsat.mp4"
poster: "/media/obs2obs_gridsat.jpg"
media_alt: "Animated GridSat-B1 11 micron infrared brightness temperature over North America and the Atlantic: observed satellite imagery beside one obs2obs ensemble member, from 6 to 120 hours lead."
slides_url: "/slides/obs2obs/index.html"
tags: ["observations", "data assimilation", "attention"]
---


Self-conceived and led end to end, from raw data to model design, training, and evaluation, in an emerging area with no established recipe.

- Trained on 18 observation sources (satellite radiances, GPS-RO, radiosondes, aircraft, surface, ocean), with a data pipeline built from raw BUFR and NOAA's NNJA archive.
- Geodesic jagged cross-attention encodes irregular observations onto an icosahedral mesh, a DCNv4 U-Net steps forward, and an attention decoder predicts each source's observations at arbitrary locations.
- The full model trains on 16 years of global observations in ~2 GPU-days on a single GH200.
- Fine-tuned the forecast model for ML data assimilation with a ~30 A100-hour fine-tune: Z500 RMSE of 38 m² s⁻² on a held-out test year, vs 46.6 m² s⁻² for NVIDIA's HealDA v1 ([details below](#data-assimilation)).
- A probabilistic version stays calibrated to 10 days (spread/skill 0.92–0.99).

<video autoplay muted loop playsinline poster="/media/obs2obs_ivt.jpg" style="width:100%;border-radius:4px">
  <source src="/media/obs2obs_ivt.mp4" type="video/mp4" />
</video>

*An atmospheric river reaching the U.S. West Coast: integrated vapor transport forecast compared with ERA5.*

## Data assimilation

Because the model already builds a global picture of the atmosphere from raw observations, it can also serve as an ML data assimilation system. I fine-tuned the full forecast model (encoder, one step of the forecaster, and decoder) to map a window of raw observations to the ERA5 analysis at the same time, using ERA5 as the training target only, never as an input. The fine-tune took about 30 A100-hours on top of the existing forecast model.

I trained on 2008–2023, selected the checkpoint on 2024, and scored 2025 once as a held-out test year. On the 1.5° grid, the analysis reaches a Z500 RMSE of 38 m² s⁻² (3.9 m), an 850 hPa temperature RMSE of 0.65 K, and a mean-sea-level-pressure RMSE of 45 Pa. NVIDIA's HealDA v1, which trains a dedicated 330M-parameter model for the same task in 1,600 H100-hours, reports 46.6 m² s⁻² for Z500.

The comparison is close but not exact: HealDA was tested on 2022 on a ~1° HEALPix grid, and the two systems use different observation sets and time windows.
