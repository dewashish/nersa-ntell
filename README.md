# Regulatory Data Hub and market surveillance platform

ntell.ai's solution for NERSA's Regulatory Data Hub and electricity market monitoring and surveillance platform.

This repository holds two things:

| Folder | What it is |
| --- | --- |
| [`prototype/`](prototype/) | The working front-end prototype, a static site on synthetic data. Deployed to Vercel as `ntell-nersa`: https://ntell-nersa.vercel.app |
| [`proposal/`](proposal/) | Source of the solution proposal deck: 39 static slides, their styles, assets and the scripts that build and check them. |

All market data in both is synthetic. Kestrel Power is a fictional participant used as the worked example throughout.

## Prototype

Plain HTML, CSS and JavaScript with no build step. Open `prototype/index.html` through any static server, for example:

```sh
cd prototype && python3 -m http.server 8080
```

`prototype/vercel.json` holds the Vercel configuration. See [`prototype/README.md`](prototype/README.md) for the pages and how the synthetic data is generated.

## Proposal deck

See [`proposal/README.md`](proposal/README.md).
