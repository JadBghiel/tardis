import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

st.set_page_config(
    page_title="Train Delay Dashboard",
    page_icon="🚄",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .main > div:first-child > div > div > div > h1 {
        text-align: center !important;
        font-size: 2.8rem !important;
        color: #23436B;
        margin-bottom: 0.5em;
        margin-top: 0.5em;
    }
    .main h2 {
        color: #3973ab;
    }
    .main {
        font-family: 'Segoe UI', 'Arial', sans-serif;
        color: #2c3e50;
    }
    .css-1iy1yzx {
        background-color: #f5f7fa !important;
    }
    .css-1d391kg, .css-1d391kg {
        background-color: #f6f9fb !important;
    }
    label, .st-b1, .st-b2 {
        color: #23436B !important;
        font-weight: 500;
    }
    .stButton>button {
        color: #fff;
        background: #3973ab;
        border-radius: 4px;
        padding: 0.5em 1.2em;
        border: none;
    }
    .stButton>button:hover {
        background: #23436B;
    }
    .stDataFrame {
        background: #fcfdfe;
        border-radius: 6px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

sns.set_style("whitegrid")
sns.set_palette("muted")


@st.cache_data
def load_data():
    return pd.read_csv("cleaned_dataset.csv")


@st.cache_resource
def load_model():
    return joblib.load("trained_decision_tree_model.pkl")


def main():
    df = load_data()
    model = load_model()

    # setup sidebae
    st.title("Train Delay Dashboard")
    st.sidebar.title("Navigation")
    section = st.sidebar.radio(
        "Go to",
        [
            "Introduction",
            "Delay Distribution",
            "Station-Level Analysis",
            "Correlation Heatmaps",
            "Real-Time Prediction",
        ],
    )

    # intro section
    if section == "Introduction":
        st.subheader("Welcome to the Train Delay Dashboard")
        st.markdown(
            """
        <div style='font-size:1.1rem; line-height:1.6;'>
        This dashboard provides actionable insights into train delays, cancellations, and punctuality rates.<br>
        <ul>
            <li><b>Delay distributions</b> (histograms, boxplots)</li>
            <li><b>Station-level performance</b></li>
            <li><b>Correlations between delay factors</b></li>
            <li><b>Real-time delay predictions</b> based on your input</li>
        </ul>
        Use the navigation menu on the left to explore different sections.
        </div>
        """,
            unsafe_allow_html=True,
        )

    # delay distribution section
    elif section == "Delay Distribution":
        st.subheader("Delay Distribution")
        st.markdown(
            "Analyze the distribution of delays across the dataset. Filter by departure station for more detail."
        )

        delay_type_options = {
            "Total Pct delay": "Total Percentage Delay",
            "Average delay of late trains at arrival": "Average Delay at Arrival",
            "Average delay of late trains at departure": "Average Delay at Departure",
        }

        delay_type_display = st.selectbox(
            "Select delay type", options=list(delay_type_options.values())
        )
        # reverse map: get df column from display string
        delay_type = [
            k for k, v in delay_type_options.items() if v == delay_type_display
        ][0]

        # single filter by station w/ search box enabled
        station_filter = st.multiselect(
            "Filter by station",
            df["Departure station"].unique(),
            key="delay_dist_station",
        )
        filtered_df = (
            df[df["Departure station"].isin(station_filter)] if station_filter else df
        )

        col1, col2 = st.columns(2)

        with col1:
            fig, ax = plt.subplots(figsize=(5, 3.5))
            sns.histplot(
                filtered_df[delay_type], kde=True, bins=30, ax=ax, color="#3973ab"
            )
            ax.set_title(f"Distribution of {delay_type_display}", fontsize=13)
            ax.set_xlabel(delay_type_display)
            st.pyplot(fig)

        with col2:
            st.write("Boxplot:")
            fig, ax = plt.subplots(figsize=(5, 3.5))
            sns.boxplot(x=filtered_df[delay_type], ax=ax, color="#65a2e1")
            ax.set_title(f"Boxplot of {delay_type_display}", fontsize=13)
            ax.set_xlabel(delay_type_display)
            st.pyplot(fig)

    # station level analysis section
    elif section == "Station-Level Analysis":
        st.subheader("Station-Level Analysis")
        st.markdown(
            "Explore average delays and cancellation rates for each departure station."
        )

        station_stats = (
            df.groupby("Departure station")
            .agg(
                {
                    "Total Pct delay": "mean",
                    "Number of cancelled trains": "sum",
                    "Number of scheduled trains": "sum",
                }
            )
            .reset_index()
        )
        station_stats["Cancellation Rate"] = (
            station_stats["Number of cancelled trains"]
            / station_stats["Number of scheduled trains"]
        ) * 100

        st.markdown("<b>Station Statistics:</b>", unsafe_allow_html=True)
        st.dataframe(
            station_stats.style.format(
                {"Total Pct delay": "{:.2f}", "Cancellation Rate": "{:.2f}"}
            ),
            use_container_width=True,
        )

        st.markdown("<b>Average Delays by Station:</b>", unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(10, 9))
        # only shor top 15 stations with highest average delay otherwise it gets too crowded
        top_stations = station_stats.sort_values(
            "Total Pct delay", ascending=False
        ).head(15)
        sns.barplot(
            data=top_stations,
            x="Total Pct delay",
            y="Departure station",
            ax=ax,
            color="#3973ab",
        )
        ax.set_title("Top 15 Stations by Avg Percentage Delay", fontsize=13)
        ax.set_xlabel("Average Percentage Delay")
        ax.set_ylabel("Departure Station")
        st.pyplot(fig)

    # correlation heatmaps section
    elif section == "Correlation Heatmaps":
        st.subheader("Correlation Between Delay Factors")
        st.markdown(
            "Analyze how different factors contribute to delays using a correlation heatmap."
        )

        correlation_columns = [
            "Pct delay due to external causes",
            "Pct delay due to infrastructure",
            "Pct delay due to traffic management",
            "Pct delay due to rolling stock",
            "Pct delay due to station management and equipment reuse",
            "Pct delay due to passenger handling (crowding, disabled persons, connections)",
        ]
        correlation_data = df[correlation_columns]

        # gen heatmap
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(
            correlation_data.corr(),
            annot=True,
            cmap="Blues",
            ax=ax,
            fmt=".2f",
            linewidths=0.5,
            cbar_kws={"shrink": 0.8},
        )
        ax.set_title("Correlation Heatmap of Delay Factors", fontsize=13)
        st.pyplot(fig)

    # real time prediction section
    elif section == "Real-Time Prediction":
        st.subheader("Real-Time Total Percentage Delay Prediction")
        st.markdown(
            "Input features below to predict the <b>total percentage delay</b>.",
            unsafe_allow_html=True,
        )

        # input fields for prediction
        st.markdown("#### Input Features")
        col_a, col_b = st.columns(2)
        with col_a:
            service = st.selectbox("Service", ["national", "international"])
            station = st.selectbox(
                "Departure Station", df["Departure station"].unique()
            )
            n_scheduled = st.number_input("Number of scheduled trains", min_value=0)
            n_cancelled = st.number_input("Number of cancelled trains", min_value=0)
            n_departure_delayed = st.number_input(
                "Number of trains delayed at departure", min_value=0
            )
            avg_departure_delay = st.number_input(
                "Average delay of late trains at departure", min_value=0.0
            )
        with col_b:
            n_arrival_delayed = st.number_input(
                "Number of trains delayed at arrival", min_value=0
            )
            avg_15min_delay = st.number_input(
                "Avg delay > 15min (if competing with flights)", min_value=0.0
            )

        input_data = pd.DataFrame(
            np.zeros((1, len(model.feature_names_in_))), columns=model.feature_names_in_
        )

        # user inputs
        if "Number of scheduled trains" in input_data.columns:
            input_data["Number of scheduled trains"] = n_scheduled
        if "Number of cancelled trains" in input_data.columns:
            input_data["Number of cancelled trains"] = n_cancelled
        if "Number of trains delayed at departure" in input_data.columns:
            input_data["Number of trains delayed at departure"] = n_departure_delayed
        if "Average delay of late trains at departure" in input_data.columns:
            input_data["Average delay of late trains at departure"] = (
                avg_departure_delay
            )
        if "Number of trains delayed at arrival" in input_data.columns:
            input_data["Number of trains delayed at arrival"] = n_arrival_delayed
        if (
            "Average delay of trains > 15min (if competing with flights)"
            in input_data.columns
        ):
            input_data[
                "Average delay of trains > 15min (if competing with flights)"
            ] = avg_15min_delay

        # handle service
        for s in ["Service_national", "Service_international"]:
            if s in input_data.columns:
                input_data[s] = 1 if s.endswith(service) else 0

        # handle stationn
        for stn_col in input_data.columns:
            if stn_col.startswith("Departure station_"):
                input_data[stn_col] = (
                    1 if stn_col == "Departure station_" + station else 0
                )

        if st.button("Predict Total Percentage Delay", type="primary"):
            prediction = model.predict(input_data)
            pred_value = float(np.ravel(prediction)[0])
            st.success(f"### Predicted Total Percentage Delay: {pred_value:.2f} %")


if __name__ == "__main__":
    main()
