from pathlib import Path

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[1]


@st.cache_data(show_spinner=False)
def snapshot_summary(path: str, modified_ns: int) -> dict[str, int]:
    data = pd.read_csv(path, low_memory=False)
    return {
        "places": len(data),
        "bird_records": int(pd.to_numeric(data.get("bird_species"), errors="coerce").notna().sum()),
        "states": len(
            {
                state.strip()
                for value in data.get("states", pd.Series(dtype=str)).dropna().astype(str)
                for state in value.split("|")
                if state.strip()
            }
        ),
    }


st.markdown(
    """
    <style>
      .home-hero {border-top:1px solid #34362f;border-bottom:1px solid #c9c5bb;padding:2.4rem 0 2rem;margin-bottom:1.5rem;}
      .home-kicker {color:#98502c;font-size:.75rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;}
      .home-hero h1 {font:400 clamp(2.7rem,7vw,5.5rem)/.95 Georgia,'Times New Roman',serif;margin:.45rem 0 1rem;letter-spacing:-.04em;}
      .home-lead {max-width:850px;font:1.24rem/1.55 Georgia,'Times New Roman',serif;color:#3f423d;}
      .guide-card {border-top:3px solid #98502c;border-bottom:1px solid #c9c5bb;padding:1.15rem 0 1.35rem;min-height:250px;}
      .guide-card h3 {font:400 1.65rem Georgia,'Times New Roman',serif;margin:.3rem 0 .6rem;}
      .guide-no {color:#98502c;font-size:.72rem;font-weight:700;letter-spacing:.13em;}
      .home-note {background:#eeeae3;border-left:3px solid #98502c;padding:1rem 1.15rem;margin:1.5rem 0;}
      .home-footer {border-top:1px solid #34362f;margin-top:2rem;padding-top:1rem;color:#565952;font-size:.9rem;}
      @media(max-width:760px){.home-hero{padding-top:1.4rem}.guide-card{min-height:auto}}
    </style>
    <div class="home-hero">
      <div class="home-kicker">Park Atlas / Wildlife guide</div>
      <h1>Wildlife Park Explorer</h1>
      <div class="home-lead">Find National Park System places that match your wildlife interests—then look beyond popularity before choosing where to go.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

data_path = PROJECT_ROOT / "data" / "parks.csv"
if data_path.exists():
    summary = snapshot_summary(str(data_path), data_path.stat().st_mtime_ns)
    m1, m2, m3 = st.columns(3)
    m1.metric("Park-system places", f"{summary['places']:,}")
    m2.metric("Bird checklist records", f"{summary['bird_records']:,}")
    m3.metric("States and territories", f"{summary['states']:,}")

st.markdown("## Choose an explorer")
st.write(
    "The two guides use the same Park Atlas project but answer different questions. "
    "Filters, charts, linked selections, detailed records, and CSV downloads remain available on both pages."
)

bird, mammal = st.columns(2, gap="large")
with bird:
    st.markdown(
        """
        <div class="guide-card">
          <div class="guide-no">01 / BIRDS</div>
          <h3>Where should a birdwatcher go?</h3>
          <p>Compare recorded bird checklist totals, locate destinations on the map, and examine whether large checklists also correspond to high visitation.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("app_pages/bird_explorer.py", label="Open Bird Explorer", icon=":material/arrow_forward:", width="stretch")

with mammal:
    st.markdown(
        """
        <div class="guide-card">
          <div class="guide-no">02 / MAMMALS</div>
          <h3>Where should a mammal enthusiast go?</h3>
          <p>Rank mammal checklist diversity, explore its distribution, and compare recorded species with annual recreation visits.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("app_pages/mammal_explorer.py", label="Open Mammal Explorer", icon=":material/arrow_forward:", width="stretch")

st.markdown(
    """
    <div class="home-note"><strong>Read the counts carefully.</strong> A checklist records different species reported for a place. It is not a live sightings feed, does not count individual animals, and does not guarantee that a visitor will see every listed species. Missing values remain unknown rather than being treated as zero.</div>
    """,
    unsafe_allow_html=True,
)

st.markdown("## How to use this site")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("**1. Narrow the choices**")
    st.write("Use geography and minimum species counts to create a shortlist.")
with c2:
    st.markdown("**2. Compare the evidence**")
    st.write("Read rankings, distributions, visitation plots, and exact table values together.")
with c3:
    st.markdown("**3. Verify before visiting**")
    st.write("Check official NPS pages for seasonal conditions, access rules, and current wildlife guidance.")

st.markdown(
    """
    <div class="home-footer">
      <strong>Sources:</strong>
      <a href="https://github.com/kirkwood-justin/park-atlas-data">Park Atlas Open Data</a> ·
      <a href="https://www.nps.gov/subjects/birds/index.htm">NPS birds</a> ·
      <a href="https://www.nps.gov/subjects/watchingwildlife/index.htm">NPS wildlife watching</a> ·
      Park Atlas compilation released under <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0</a>.
    </div>
    """,
    unsafe_allow_html=True,
)
