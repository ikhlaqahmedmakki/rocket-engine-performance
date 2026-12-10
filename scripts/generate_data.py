import os
import numpy as np
import pandas as pd

def generate_data():
    np.random.seed(42)
    n_rows = 500
    
    test_id = [f"TEST_{i:03d}" for i in range(1, n_rows + 1)]
    chamber_pressure_psi = np.random.uniform(300, 3000, n_rows)
    chamber_temperature_k = np.random.uniform(2500, 3800, n_rows)
    mass_flow_rate_kg_s = np.random.uniform(10, 100, n_rows)
    exhaust_velocity_m_s = np.random.uniform(2000, 4500, n_rows)
    
    df = pd.DataFrame({
        "test_id": test_id,
        "chamber_pressure_psi": chamber_pressure_psi,
        "chamber_temperature_k": chamber_temperature_k,
        "mass_flow_rate_kg_s": mass_flow_rate_kg_s,
        "exhaust_velocity_m_s": exhaust_velocity_m_s
    })
    
    # Introduce a few missing values in various columns
    missing_indices = np.random.choice(n_rows, size=15, replace=False)
    col_to_miss = np.random.choice(["chamber_pressure_psi", "chamber_temperature_k", "mass_flow_rate_kg_s", "exhaust_velocity_m_s"], size=15)
    
    for idx, col in zip(missing_indices, col_to_miss):
        df.loc[idx, col] = np.nan
        
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/engine_test_data.csv", index=False)
    print("Dataset generated successfully at data/raw/engine_test_data.csv")

if __name__ == "__main__":
    generate_data()
