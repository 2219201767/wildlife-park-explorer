# Wildlife Park Explorer

One Streamlit website combines the group's two interactive guides:

- **Home** — project introduction, interpretation notes, and internal links.
- **Bird Explorer** — the complete supplied Bird Explorer: geography and park-type filters, state map, linked rankings and charts, place details, the full custom sound panel, accessible alternatives, complete table, and CSV download.
- **Mammal Explorer** — the original supplied HTML/JavaScript experience embedded as an isolated Streamlit component: filters, photo ranking, linked distribution and visitation charts, nearby-place comparison, synchronized details, selection sounds, complete table, and CSV download.

The shared visual design uses the warm paper-and-rust style from the Mammal Explorer.

## Run locally

```bash
cd "/Users/wendyzheng/Documents/New project 4/wildlife_park_explorer"
python3 -m pip install -r requirements.txt
python3 -m streamlit run streamlit_app.py
```

The local address is normally `http://localhost:8501`. That address works only
on the computer running Streamlit; use the deployed `streamlit.app` URL when
sharing with a phone or teammate.

## Deploy on Streamlit Community Cloud

1. Upload this entire folder to the `wildlife-park-explorer` GitHub repository.
2. Create or reboot the Community Cloud app.
3. Select branch `main` and main file `streamlit_app.py`.
4. Share the resulting public `https://...streamlit.app` URL.

Keep every file in `data/`. `mammal_photos.json.gz` stores all 302 original
park photographs separately so the source remains small enough for GitHub.
`us_states.geojson` supplies the Bird Explorer's clickable state boundaries.
The files in `mammal_original/` preserve the supplied Mammal Explorer markup,
styles, and browser interactions while reusing the compressed photo map.

## Data

The project uses the public [Park Atlas dataset](https://github.com/kirkwood-justin/park-atlas-data),
including `parks.csv` and `wildlife_checklist_counts.csv`. Park Atlas releases
its compilation under CC0 1.0. Checklist counts are not live sightings and do
not guarantee that a visitor will observe every listed species.
