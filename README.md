# alittlesoundstudios.com

The website for alittlesound studios. Pushing to `main` builds and publishes it (GitHub Pages, see
`.github/workflows/pages.yml`).

- **Add or change a plug-in:** edit `data/plugins.json`. The two with the latest `added` date show on the home page;
  `category` puts it under Instruments, Effects or MIDI tools; `checkout` is its Polar checkout link.
  Put its screenshot in `static/img/plugins/` and name the file in `screenshot`.
- **Bundles:** `data/bundles.json` (name, price, the plug-ins in it, its Polar checkout link). They show on
  `/bundles/`, and each plug-in's buy box names the bundles it's in.
- **Site-wide details** (email, About story, socials, the Polar customer portal link): `data/site.json`.
- **Look:** `static/css/site.css`. **Pages:** `build.py`.
- **User manuals:** `manuals/<slug>.md` becomes `/plugins/<slug>/manual/`; its screenshot is
  `static/img/manuals/<slug>.png` and its PDF `static/manuals/<Name>-manual.pdf`. The plug-ins link to these addresses.
  The text comes from the manuals in the plug-ins' repository (`docs/manuals`), where the PDFs are built.
- **Build locally:** `pip install -r requirements.txt` once (Python-Markdown, for the manual pages), then
  `python3 build.py` (or `--preview` for links that work when opening the files directly),
  then open `_site/index.html`.
