import os
import shutil
import pandas as pd
import matplotlib.pyplot as plt

def generate_visualizations():
    processed_path = "data/processed/engine_performance.csv"
    if not os.path.exists(processed_path):
        raise FileNotFoundError(f"Processed data file not found at {processed_path}")
        
    df = pd.read_csv(processed_path)
    
    os.makedirs("reports/charts", exist_ok=True)
    os.makedirs("images", exist_ok=True)
    
    # 1. Chamber Pressure vs. Thrust (scatter)
    plt.figure(figsize=(8, 6))
    plt.scatter(df["chamber_pressure_psi"], df["thrust_n"], alpha=0.7, color="tab:blue")
    plt.title("Chamber Pressure vs. Thrust")
    plt.xlabel("Chamber Pressure (psi)")
    plt.ylabel("Thrust (N)")
    plt.grid(True, linestyle="--", alpha=0.5)
    chart1_path = "reports/charts/pressure_vs_thrust.png"
    plt.savefig(chart1_path, dpi=300, bbox_inches="tight")
    plt.close()
    
    # 2. Mass Flow Rate vs. Thrust (scatter)
    plt.figure(figsize=(8, 6))
    plt.scatter(df["mass_flow_rate_kg_s"], df["thrust_n"], alpha=0.7, color="tab:orange")
    plt.title("Mass Flow Rate vs. Thrust")
    plt.xlabel("Mass Flow Rate (kg/s)")
    plt.ylabel("Thrust (N)")
    plt.grid(True, linestyle="--", alpha=0.5)
    chart2_path = "reports/charts/flow_vs_thrust.png"
    plt.savefig(chart2_path, dpi=300, bbox_inches="tight")
    plt.close()
    
    # 3. Chamber Temperature vs. Specific Impulse (line / sorted scatter)
    plt.figure(figsize=(8, 6))
    df_sorted = df.sort_values("chamber_temperature_k")
    plt.plot(df_sorted["chamber_temperature_k"], df_sorted["specific_impulse_s"], color="tab:red", linewidth=1.5)
    plt.title("Chamber Temperature vs. Specific Impulse")
    plt.xlabel("Chamber Temperature (K)")
    plt.ylabel("Specific Impulse (s)")
    plt.grid(True, linestyle="--", alpha=0.5)
    chart3_path = "reports/charts/temp_vs_isp.png"
    plt.savefig(chart3_path, dpi=300, bbox_inches="tight")
    plt.close()
    
    # 4. Thrust Distribution (histogram)
    plt.figure(figsize=(8, 6))
    plt.hist(df["thrust_n"], bins=20, color="tab:green", edgecolor="black", alpha=0.7)
    plt.title("Thrust Distribution")
    plt.xlabel("Thrust (N)")
    plt.ylabel("Frequency")
    plt.grid(True, linestyle="--", alpha=0.5)
    chart4_path = "reports/charts/thrust_dist.png"
    plt.savefig(chart4_path, dpi=300, bbox_inches="tight")
    plt.close()
    
    # Copy and rename charts to images/ folder
    shutil.copy("reports/charts/pressure_vs_thrust.png", "images/pressure_vs_thrust.png")
    shutil.copy("reports/charts/flow_vs_thrust.png", "images/flow_vs_thrust.png")
    shutil.copy("reports/charts/temp_vs_isp.png", "images/temp_vs_isp.png")
    shutil.copy("reports/charts/thrust_dist.png", "images/thrust_dist.png")
    
    print("Visualizations generated and copied to images/ successfully.")

if __name__ == "__main__":
    generate_visualizations()
