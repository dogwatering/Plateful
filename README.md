# Plateful

A calorie and macro tracker with an EAN barcode scanner, daily sugar limit, themes and an app lock. It is a static web app that runs entirely in the browser. Food data comes from [Open Food Facts](https://world.openfoodfacts.org) (ODbL).

## Using it

Open the published address on your iPhone in Safari, then Share > Add to Home Screen. It needs https for the camera, installing and offline use.

## What is in this repo

- Files in the root (`index.html`, `sw.js`, `version.json`, `manifest.webmanifest`, icons) are the built app. Publish the root as-is.
- `src/` holds the source: `template.html` is the app, `build.py` (run `python3 src/build.py`, needs Pillow) stamps the version and writes the root files, `version.txt` is the current version.

## Publishing

- **GitHub Pages:** Settings > Pages > Deploy from a branch > `main` / root.
- **Netlify:** Add new site > Import from Git > pick this repo, leave the build command empty and set the publish directory to `/`. Every push then deploys by itself.

## Updating

Replace the files in the root with the new build and commit. Installed copies notice the new `version.json` by themselves and offer an Update button, and show a What's new screen on the next open.
