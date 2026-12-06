from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "parks.csv"


@st.cache_data
def load_data() -> pd.DataFrame:
    data = pd.read_csv(DATA_PATH)
    data["bird_species"] = pd.to_numeric(data["bird_species"], errors="coerce")
    data["visitors_2025"] = pd.to_numeric(data["visitors_2025"], errors="coerce")
    data["latitude"] = pd.to_numeric(data["latitude"], errors="coerce")
    data["longitude"] = pd.to_numeric(data["longitude"], errors="coerce")
    return data


parks = load_data()
bird_data = parks.dropna(subset=["bird_species"]).copy()

st.title("🐦 Birdwatcher's Guide")
st.markdown(
    "### The best-known birding opportunities are spread across many kinds of "
    "National Park System places—not only traditional National Parks."
)
st.write(
    "Use the three short stories below to see where bird checklist richness is "
    "highest, which types of park units stand out, and whether popular places "
    "also tend to have more recorded bird species."
)

metric1, metric2, metric3 = st.columns(3)
metric1.metric("Places with bird data", f"{len(bird_data):,}")
metric2.metric("Median checklist count", f"{bird_data['bird_species'].median():,.0f}")
metric3.metric("Highest checklist count", f"{bird_data['bird_species'].max():,.0f}")

st.caption(
    "Important: bird_species is a checklist-based species count associated with "
    "each place. It is not a count of individual birds seen during one visit."
)

st.divider()
st.header("Story 1 · The richest bird checklists")
st.write(
    "The locations with the largest recorded checklists include national parks, "
    "recreation areas, seashores, and monuments. This broadens the usual picture "
    "of where a birdwatcher might look first."
)

top_birds = bird_data.nlargest(10, "bird_species").sort_values("bird_species")
top_birds["place_label"] = top_birds["name"] + " (" + top_birds["unit_type"] + ")"

top_chart = px.bar(
    top_birds,
    x="bird_species",
    y="place_label",
    orientation="h",
    labels={"bird_species": "Recorded bird species", "place_label": "Place"},
    color="bird_species",
    color_continuous_scale="Tealgrn",
)
top_chart.update_layout(
    height=520,
    coloraxis_showscale=False,
    margin=dict(l=10, r=10, t=20, b=10),
)
st.plotly_chart(top_chart, use_container_width=True)

leader = bird_data.loc[bird_data["bird_species"].idxmax()]
st.success(
    f"{leader['name']} has the highest checklist count in this dataset: "
    f"{leader['bird_species']:,.0f} species."
)

st.divider()
st.header("Story 2 · Park type changes the picture")
st.write(
    "To avoid drawing conclusions from tiny groups, this comparison includes "
    "only unit types with at least five places reporting bird data. The median is "
    "used because a few extremely high values can distort an average."
)

type_summary = (
    bird_data.groupby("unit_type", as_index=False)
    .agg(
        median_bird_species=("bird_species", "median"),
        reporting_places=("bird_species", "size"),
    )
    .query("reporting_places >= 5")
    .sort_values("median_bird_species")
)

type_chart = px.bar(
    type_summary,
    x="median_bird_species",
    y="unit_type",
    orientation="h",
    hover_data=["reporting_places"],
    labels={
        "median_bird_species": "Median recorded bird species",
        "unit_type": "Park unit type",
        "reporting_places": "Places reporting bird data",
    },
    color="median_bird_species",
    color_continuous_scale="Blugrn",
)
type_chart.update_layout(
    height=560,
    coloraxis_showscale=False,
    margin=dict(l=10, r=10, t=20, b=10),
)
st.plotly_chart(type_chart, use_container_width=True)

best_type = type_summary.iloc[-1]
st.info(
    f"Among unit types with at least five reporting places, "
    f"{best_type['unit_type']} has the highest median checklist count "
    f"({best_type['median_bird_species']:,.0f} species)."
)

st.divider()
st.header("Story 3 · Popularity and bird richness")
st.write(
    "Each dot is one place with both visitation and bird data. The visitor axis "
    "uses a logarithmic scale because annual visitation varies by several orders "
    "of magnitude."
)

scatter_data = parks.dropna(subset=["bird_species", "visitors_2025"]).copy()
scatter_data = scatter_data[scatter_data["visitors_2025"] > 0]
correlation = scatter_data["bird_species"].corr(scatter_data["visitors_2025"])

scatter_chart = px.scatter(
    scatter_data,
    x="visitors_2025",
    y="bird_species",
    color="unit_type",
    hover_name="name",
    log_x=True,
    opacity=0.72,
    labels={
        "visitors_2025": "Reported 2025 recreation visits (log scale)",
        "bird_species": "Recorded bird species",
        "unit_type": "Park unit type",
    },
)
scatter_chart.update_layout(
    height=580,
    legend_title_text="Park unit type",
    margin=dict(l=10, r=10, t=20, b=10),
)
st.plotly_chart(scatter_chart, use_container_width=True)
st.write(
    f"The Pearson correlation is **{correlation:.2f}**, indicating a modest "
    "positive relationship. Popularity may contribute to more observations and "
    "reporting, but visitation alone does not explain bird richness."
)

st.divider()
st.header("Explore · Find a place for birdwatching")
st.write(
    "Choose your preferences, then inspect the map and select a location for a "
    "quick summary."
)

state_options = sorted(
    {
        state.strip()
        for state_group in bird_data["states"].dropna().astype(str)
        for state in state_group.split("|")
        if state.strip()
    }
)
unit_options = sorted(bird_data["unit_type"].dropna().unique())

filter1, filter2, filter3, filter4 = st.columns([1, 1.4, 1.2, 1])
with filter1:
    selected_state = st.selectbox("State", ["All"] + state_options)
with filter2:
    selected_types = st.multiselect(
        "Park unit type",
        unit_options,
        placeholder="All unit types",
    )
with filter3:
    minimum_birds = st.slider(
        "Minimum bird species",
        min_value=0,
        max_value=int(bird_data["bird_species"].max()),
        value=150,
        step=10,
    )
with filter4:
    fee_free_only = st.checkbox("Fee-free only")

filtered = bird_data[bird_data["bird_species"] >= minimum_birds].copy()

if selected_state != "All":
    filtered = filtered[
        filtered["states"]
        .fillna("")
        .str.split("|")
        .apply(lambda values: selected_state in values)
    ]
if selected_types:
    filtered = filtered[filtered["unit_type"].isin(selected_types)]
if fee_free_only:
    filtered = filtered[filtered["fee_free"] == True]  # noqa: E712

filtered = filtered.sort_values("bird_species", ascending=False)
st.write(f"**{len(filtered)} places match your filters.**")

if filtered.empty:
    st.warning("No places match these filters. Try lowering the minimum bird count.")
else:
    map_data = filtered.dropna(subset=["latitude", "longitude"]).rename(
        columns={"latitude": "lat", "longitude": "lon"}
    )
    if not map_data.empty:
        st.map(map_data[["lat", "lon"]], size=70, color="#138A72")

    selected_name = st.selectbox("Select a place for details", filtered["name"])
    selected = filtered.loc[filtered["name"] == selected_name].iloc[0]

    detail1, detail2, detail3, detail4 = st.columns(4)
    detail1.metric("Bird species", f"{selected['bird_species']:,.0f}")
    detail2.metric("Unit type", selected["unit_type"])
    detail3.metric("State(s)", selected["states"])
    detail4.metric("Fee-free", "Yes" if selected["fee_free"] else "No")

    visits_text = (
        "Not reported"
        if pd.isna(selected["visitors_2025"])
        else f"{selected['visitors_2025']:,.0f}"
    )
    st.write(
        f"**{selected['name']}** is designated as **{selected['designation']}**. "
        f"Its reported 2025 recreation visitation is **{visits_text}**."
    )

    st.dataframe(
        filtered[
            ["name", "states", "unit_type", "bird_species", "visitors_2025", "fee_free"]
        ].rename(
            columns={
                "name": "Place",
                "states": "State(s)",
                "unit_type": "Unit type",
                "bird_species": "Bird species",
                "visitors_2025": "2025 visits",
                "fee_free": "Fee-free",
            }
        ),
        hide_index=True,
        use_container_width=True,
    )

st.divider()
st.header("How to read this page")
st.markdown(
    "- A high checklist count suggests that many bird species are associated "
    "with the location; it does not guarantee that every species will be seen.\n"
    "- Missing bird or visitor values are kept as missing rather than being "
    "treated as zero.\n"
    "- Checklist size can reflect habitat diversity, observation effort, and "
    "reporting practices, so the charts show associations rather than causes."
)

st.link_button(
    "Dataset source and documentation",
    "https://github.com/kirkwood-justin/park-atlas-data",
)
