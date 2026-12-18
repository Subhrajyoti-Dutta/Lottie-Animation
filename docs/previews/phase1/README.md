# Phase 1 static previews

Design-only previews, not production code. The real Remotion components are
built in Phase 2 using the same geometry.

Re-render (from the repo root):

```
npm i --prefix /tmp/fonts @fontsource/fredoka @fontsource/inter @fontsource/baloo-2 @fontsource/dm-sans
node docs/previews/phase1/src/render.mjs /tmp/fonts/node_modules/@fontsource
```

Needs Node 18+ and Playwright with Chromium.
