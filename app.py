import streamlit as st
import pandas as pd
from scheduler import run_scheduler

# Page Title
st.title("🚌 Bus Charging Scheduler")

# Scenario Selection
scenario = st.selectbox(
    "Choose Scenario",
    [
        "scenario1",
        "scenario2",
        "scenario3",
        "scenario4",
        "scenario5"
    ]
)

# Load Scenario Data
df = pd.read_csv(f"scenarios/{scenario}.csv")

# Show Input Data
st.subheader("📋 Scenario Input")

st.dataframe(df, use_container_width=True)

# Run Scheduler
schedule_df = run_scheduler(df)

# Show Scheduler Output
st.subheader("⚡ Bus Timetable")

st.dataframe(schedule_df, use_container_width=True)
st.subheader("🔋 Station B Schedule")

b_schedule = schedule_df[
    schedule_df["charging_plan"].str.contains("B")
]

st.dataframe(
    b_schedule[
        [
            "bus_id",
            "operator",
            "direction",
            "arrival_B",
            "wait_time"
        ]
    ],
    use_container_width=True
)

st.subheader("🔋 Station D Schedule")

d_schedule = schedule_df[
    schedule_df["charging_plan"].str.contains("D")
]

st.dataframe(
    d_schedule[
        [
            "bus_id",
            "operator",
            "direction",
            "arrival_D"
        ]
    ],
    use_container_width=True
)

# Summary
st.subheader("📊 Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Buses", len(df))

with col2:
    st.metric(
        "Bengaluru → Kochi",
        len(df[df["direction"] == "BK"])
    )

with col3:
    st.metric(
        "Kochi → Bengaluru",
        len(df[df["direction"] == "KB"])
    )