# nature-palette

A Claude Code skill for colouring scientific figures the way Nature figures do: **two base colours + one accent colour**.

16 palettes sampled from figure panels in 13 open-access (CC BY 4.0) Nature papers, plus the rules they share and small Python helpers.

![16 palettes](overview.png)

## Rules

1. **Accent colour only for the conclusion.** In 13 of 16 panels the accent covers less than 5% of the area.
2. **Keep the base colours greyish.** 11 of 16 use black, white, grey or something close to grey as the base.
3. **Cool base, warm accent.** 9 of 16 use a cool or neutral base and finish with a touch of red, rose or orange.
4. **One hue can be enough.** Before adding another hue, spread the lightness of the one you have.

By chart type:

| Chart | Approach | Palette |
|---|---|---|
| Bar | Controls in grey, only your method in colour | P |
| Heatmap | Cool and warm ends with a light colour in the middle | D |
| Tree / network | Black and grey skeleton, one path in red | L, M |
| Map | Land in light grey, data in a single-hue gradient | J |
| Scatter / UMAP | Other groups pale, only the group you discuss in the accent | A, K |

Then check: convert the figure to greyscale; the key element should still stand out.

## Install

```bash
git clone https://github.com/liranmao/nature-palette ~/.claude/skills/nature-palette
```

Claude Code picks it up the next session. It triggers on requests such as "配色", "Nature 风格配色" or "make this figure highlight X".

## Python helpers

```python
import os, sys; sys.path.insert(0, os.path.expanduser("~/.claude/skills/nature-palette"))
from palettes import get, highlight, ramp, diverging, shades, grayscale_check, accent_share, show_all

b1, b2, ac = get("P")                                         # three hex codes
colors = highlight(["Ours", "A", "B"], focus="Ours", key="bar") # focus coloured, others grey
cmap = ramp("map")                                            # single-hue gradient
cmap = diverging("heatmap")                                   # cool–light–warm
grayscale_check("fig.png")                                    # writes fig_gray_check.png
```

Needs `matplotlib`, `numpy`, `Pillow`.

## Sources

Colours were sampled from these papers (all Nature, CC BY 4.0). Only hex values are included here, no figure images.

| Key | Paper | DOI |
|---|---|---|
| G, P | Abramson et al. 2024, Fig. 1 | 10.1038/s41586-024-07487-w |
| H | Stiller et al. 2024, Fig. 1b | 10.1038/s41586-024-07323-1 |
| I | Zhou et al. 2022, Fig. 1a | 10.1038/s41586-022-04808-9 |
| J | Mo et al. 2023, Fig. 1b | 10.1038/s41586-023-06723-z |
| K | Dorkenwald et al. 2024, Fig. 3b | 10.1038/s41586-024-07558-y |
| L | Schlegel et al. 2024, Fig. 1a | 10.1038/s41586-024-07686-5 |
| M | Paoli et al. 2022, Fig. 3a | 10.1038/s41586-022-04862-3 |
| N | Cagan et al. 2022, Fig. 1b | 10.1038/s41586-022-04618-z |
| O | Wang et al. 2022, Fig. 1a | 10.1038/s41586-022-05053-w |
| E | Nature 2026, Fig. 2g | 10.1038/s41586-026-10469-9 |
| A, B | Galeano Niño et al. 2022, Fig. 1 | 10.1038/s41586-022-05435-0 |
| C, D | Kanemaru et al. 2023, Figs. 2, 4 | 10.1038/s41586-023-06311-1 |
| F | Lake et al. 2023, Fig. 3e,f | 10.1038/s41586-023-05769-3 |

The statistics in the rules come from measuring the 16 cropped panels; treat them as rules of thumb.
