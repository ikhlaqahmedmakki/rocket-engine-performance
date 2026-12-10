import os
import pandas as pd
import numpy as np

def calculate_performance():
    raw_path = "data/raw/engine_test_data.csv"
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Raw data file not found at {raw_path}")
        
    df = pd.read_csv(raw_path)
    
    # Clean data (drop missing values)
    df_clean = df.dropna().copy()
    
    # Calculate Thrust (N) = mass_flow_rate * exhaust_velocity
    df_clean["thrust_n"] = df_clean["mass_flow_rate_kg_s"] * df_clean["exhaust_velocity_m_s"]
    
    # Calculate Specific Impulse (Isp) = Thrust / (mass_flow_rate * 9.81)
    df_clean["specific_impulse_s"] = df_clean["thrust_n"] / (df_clean["mass_flow_rate_kg_s"] * 9.81)
    
    os.makedirs("data/processed", exist_ok=True)
    processed_path = "data/processed/engine_performance.csv"
    df_clean.to_csv(processed_path, index=False)
    print(f"Processed data saved to {processed_path}")
    
    # Summary report of max, min, and average Thrust and Isp
    summary_data = {
        "metric": ["thrust_n", "specific_impulse_s"],
        "min": [df_clean["thrust_n"].min(), df_clean["specific_impulse_s"].min()],
        "max": [df_clean["thrust_n"].max(), df_clean["specific_impulse_s"].max()],
        "mean": [df_clean["thrust_n"].mean(), df_clean["specific_impulse_s"].mean()]
    }
    summary_df = pd.DataFrame(summary_data)
    
    os.makedirs("reports", exist_ok=True)
    summary_path = "reports/summary_stats.csv"
    summary_df.to_csv(summary_path, index=False)
    print(f"Summary stats saved to {summary_path}")

if __name__ == "__main__":
    calculate_performance()
