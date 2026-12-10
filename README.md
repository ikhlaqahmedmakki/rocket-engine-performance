# Rocket Engine Performance

This project computes performance metrics for rocket engines using synthetic test data.

## What It Does
It generates synthetic engine test data with 500 rows and cleans missing values.
Then it calculates engine thrust and specific impulse.
Finally, it outputs CSV reports and chart images.

## Performance Formulas
- Thrust (N) = mass_flow_rate * exhaust_velocity
- Specific Impulse (Isp) = Thrust / (mass_flow_rate * 9.81)

## Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib

## How to Run It
1. Create a virtual environment and activate it.
2. Install the required packages using pip install -r requirements.txt.
3. Run python run_pipeline.py.

## Dataset Note
The dataset used in this project is synthetic and generated for demonstration purposes.

## Charts

![Pressure vs Thrust](images/pressure_vs_thrust.png)

![Flow vs Thrust](images/flow_vs_thrust.png)

![Temp vs Isp](images/temp_vs_isp.png)

![Thrust Distribution](images/thrust_dist.png)
