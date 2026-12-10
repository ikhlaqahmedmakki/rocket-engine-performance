import sys
import os

# Add src to python path so scripts/src modules can be imported easily if needed
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from scripts.generate_data import generate_data
from src.calculate_performance import calculate_performance
from src.visualize import generate_visualizations

def main():
    print("Starting Rocket Engine Performance Pipeline...")
    
    print("\n[Step 1] Generating synthetic dataset...")
    generate_data()
    
    print("\n[Step 2] Calculating engine performance metrics...")
    calculate_performance()
    
    print("\n[Step 3] Generating visualizations and reports...")
    generate_visualizations()
    
    print("\nPipeline completed successfully!")

if __name__ == "__main__":
    main()
