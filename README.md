# NewtonCandle

A single-viewport hero landing page with a crossfading background-video switcher, built with React, TypeScript, Vite, and Tailwind CSS v4. The entire app lives in `src/App.tsx` with the CSS in `src/index.css`.

## Features

- **Video switcher** — four background videos crossfaded over 1000ms, with a click cooldown that ignores clicks mid-transition
- **Dark mode** — when the third video ("Deep Woods") is active, all hero content transitions to `#182C41` over 700ms; the navbar and bottom stats remain white
- **Liquid glass** — frosted-glass pills for the badge, nav, and email capture (`.liquid-glass` in `src/index.css`)
- **Gradient fallbacks** — each video layer sits on a themed CSS gradient, so the page never flashes black and still looks intentional if a video fails to load
- **Responsive** — hamburger nav and wrapped stats on mobile; inline nav pill and pipe-separated stats on desktop

## Video sources

Background footage streams from Mixkit's CDN. To swap in your own footage, edit the `VIDEOS` array at the top of `src/App.tsx` — each entry has a `label`, `src`, and gradient `fallback`.

## Development

```bash
npm install
npm run dev      # start dev server
npm run build    # typecheck + production build
npm run preview  # serve the production build
```
