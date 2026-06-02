# Bus Charging Scheduler

## Overview

A Streamlit-based scheduler for allocating charging stations to electric buses traveling between Bengaluru and Kochi.

## Features

* Scenario selection
* Charging plan generation
* Bus timetable
* Station schedules
* Queue-aware charging allocation

## Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Assumptions

* Battery range: 240 km
* Charging duration: 25 minutes
* One charger per station

## Future Improvements

* Multiple chargers
* Dynamic charging durations
* Cost optimization
* ML-based congestion prediction
