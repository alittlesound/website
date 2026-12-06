# alittlesoundstudios.com

The website for alittlesound studios. Pushing to `main` builds and publishes it (GitHub Pages, see
`.github/workflows/pages.yml`).

- **Add or change a plug-in:** edit `data/plugins.json`. The two with the latest `added` date show on the home page;
  `category` puts it under Instruments, Effects or MIDI tools; `checkout` is its Polar checkout link.
  Put its screenshot in `static/img/plugins/` and name the file in `screenshot`.
- **Site-wide details** (email, About story, socials, the Polar customer portal link): `data/site.json`.
- **Look:** `static/css/site.css`. **Pages:** `build.py`.
- **Build locally:** `python3 build.py` (or `--preview` for links that work when opening the files directly),
  then open `_site/index.html`.
