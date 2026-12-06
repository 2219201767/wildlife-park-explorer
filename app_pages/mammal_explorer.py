from pathlib import Path

from mammal_original_component import render_mammal_explorer


render_mammal_explorer(data_dir=Path(__file__).resolve().parents[1] / "data")
