from pathlib import Path

from mammal_page import render_mammal_page


render_mammal_page(data_dir=Path(__file__).resolve().parents[1] / "data")
