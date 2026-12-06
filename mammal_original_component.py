"""Render the original Mammal Explorer as an isolated Streamlit component.

The supplied HTML used a custom JavaScript interface that cannot be recreated
faithfully with native Plotly selection events. This component preserves that
interface while reusing the repository's compressed photo map and local CSVs.
"""

from __future__ import annotations

import gzip
import json
from pathlib import Path

import streamlit as st


_ROOT = Path(__file__).resolve().parent
_ASSET_DIR = _ROOT / "mammal_original"


@st.cache_resource(show_spinner=False)
def _load_photo_map(path: str, modified_ns: int) -> dict[str, str]:
    """Load the original 302 embedded park photos once per server process."""
    del modified_ns
    with gzip.open(path, "rt", encoding="utf-8") as source:
        return json.load(source)


@st.cache_data(show_spinner=False)
def _load_csv_text(path: str, modified_ns: int) -> str:
    """Read a local Park Atlas CSV for reliable deployment without fetches."""
    del modified_ns
    return Path(path).read_text(encoding="utf-8")


_HTML = (_ASSET_DIR / "body.html").read_text(encoding="utf-8")
_CSS = (_ASSET_DIR / "styles.css").read_text(encoding="utf-8")
_CORE_JS = (_ASSET_DIR / "app.js").read_text(encoding="utf-8")

_JS_PREFIX = r"""
const mammalExplorerInstances = new WeakMap()

export default function (component) {
  const { parentElement } = component
  const existing = mammalExplorerInstances.get(parentElement)
  if (existing) return existing.cleanup

  const root = parentElement
  const payload = component.data || {}
"""

_JS_SUFFIX = r"""
  root.querySelectorAll('a[href^="#"]').forEach((link) => {
    link.onclick = (event) => {
      const target = root.getElementById(link.getAttribute('href').slice(1))
      if (target) {
        event.preventDefault()
        target.scrollIntoView({ behavior: 'smooth', block: 'start' })
      }
    }
  })

  const cleanup = () => {
    try {
      if (currentTone) currentTone.stop()
      if (audio) audio.close()
    } catch (error) {
      console.debug('Mammal Explorer audio cleanup', error)
    }
    mammalExplorerInstances.delete(parentElement)
  }
  mammalExplorerInstances.set(parentElement, { cleanup })
  return cleanup
}
"""

_MAMMAL_EXPLORER = st.components.v2.component(
    "wildlife_park_explorer.mammal_original",
    html=_HTML,
    css=_CSS,
    js=_JS_PREFIX + _CORE_JS + _JS_SUFFIX,
    isolate_styles=True,
)


def render_mammal_explorer(data_dir: Path) -> None:
    """Mount the complete supplied Mammal Explorer with its original behavior."""
    photo_path = data_dir / "mammal_photos.json.gz"
    parks_path = data_dir / "parks.csv"
    wildlife_path = data_dir / "wildlife_checklist_counts.csv"

    missing = [
        str(path.name)
        for path in (photo_path, parks_path, wildlife_path)
        if not path.is_file()
    ]
    if missing:
        st.error(
            "The Mammal Explorer cannot load because required project files are "
            f"missing: {', '.join(missing)}.",
            title="Missing Mammal Explorer files",
        )
        return

    payload = {
        "photoMap": _load_photo_map(str(photo_path), photo_path.stat().st_mtime_ns),
        "parksCsv": _load_csv_text(str(parks_path), parks_path.stat().st_mtime_ns),
        "wildlifeCsv": _load_csv_text(
            str(wildlife_path), wildlife_path.stat().st_mtime_ns
        ),
    }
    _MAMMAL_EXPLORER(
        key="mammal-original-explorer",
        data=payload,
        width="stretch",
        height="content",
    )
