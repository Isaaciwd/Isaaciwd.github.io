---
title: "Observation-to-Observation Weather Forecasting"
order: 2
featured: true
headline: "Forecasts directly from 18 raw observation sources; trains in ~2 GPU-days"
description: "Encodes irregular satellite, radiosonde, aircraft, and surface observations onto a global mesh, steps the atmosphere forward, and predicts any observation at any location."
video: "/media/obs2obs_gridsat.mp4"
poster: "/media/obs2obs_gridsat.jpg"
media_alt: "Animated GridSat-B1 11 micron infrared brightness temperature over North America and the Atlantic: observed satellite imagery beside one obs2obs ensemble member, from 6 to 120 hours lead."
# slides_url: "https://isaaciwd.github.io/Group-Meeting-Talk-2026-11/22"   # TODO: restore once the per-project decks are built
tags: ["observations", "data assimilation", "attention"]
---

<!-- DRAFT: wording taken from the resume. -->

Self-conceived and led end to end, from raw data to model design, training, and evaluation, in an emerging area with no established recipe.

- Trained on 18 observation sources (satellite radiances, GPS-RO, radiosondes, aircraft, surface, ocean), with a data pipeline built from raw BUFR and NOAA's NNJA archive.
- Geodesic jagged cross-attention encodes irregular observations onto an icosahedral mesh, a DCNv4 U-Net steps forward, and an attention decoder predicts any observation at any location.
- The full model trains on 16 years of global observations in ~2 GPU-days on a single GH200.
- Adapted to observation-to-ERA5 analysis (ML data assimilation), with 500 hPa errors competitive with NVIDIA's HealDA v1 at ~200× less training compute.
- A probabilistic version stays calibrated to 10 days (spread/skill 0.92–0.99).

<video autoplay muted loop playsinline poster="/media/obs2obs_ivt.jpg" style="width:100%;border-radius:4px">
  <source src="/media/obs2obs_ivt.mp4" type="video/mp4" />
</video>

*An atmospheric river reaching the U.S. West Coast: integrated vapor transport forecast compared with ERA5.*
