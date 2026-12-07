# Best AI Video Formula for Animation — Milo the Orange Cat and the Rain Lantern (Round 2)

[![make.fun](https://make.fun/badge.svg)](https://make.fun/competitions/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![entry](https://make.fun/badge-entry.svg)](https://make.fun/competitions/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![round 2](https://make.fun/badge-round-2.svg)](https://make.fun/competitions/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Round 2 entry for the [make.fun](https://make.fun/competitions/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) bounty **Best AI Video Formula for Animation — Lock Character, Sound & Quality**.

`main.py` writes a compact, repeatable AI animation video formula (999 characters) to `/output/entry.txt`: a full character sheet for Milo the orange tabby (palette hexes, proportions, expressions), a fixed seed (4242) plus reference image carried into every scene, a prompt template with a negative prompt, the Pika 2.2 / Runway Gen-4 tool chain, a sound lock (one 1.2s meow clip, rain loop −18dB, piano C major 80 BPM), three timed scenes, a 6-step workflow with a 5-item QA checklist, and last-frame carry-over between scenes.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: two runs produce byte-identical output.

## Referral

Built for make.fun — join with referral code `4thwrkqf`: https://make.fun/r/4thwrkqf
