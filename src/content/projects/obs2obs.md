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
- Adapted the encoder to ML data assimilation, training it to predict ERA5 from observations: Z500 RMSE of 4.5 m at 1.5°, comparable to NVIDIA's HealDA v1 (~4.75 m at ~1°).
- A probabilistic version stays calibrated to 10 days (spread/skill 0.92–0.99).

<video autoplay muted loop playsinline poster="/media/obs2obs_ivt.jpg" style="width:100%;border-radius:4px">
  <source src="/media/obs2obs_ivt.mp4" type="video/mp4" />
</video>

*An atmospheric river reaching the U.S. West Coast: integrated vapor transport forecast compared with ERA5.*
