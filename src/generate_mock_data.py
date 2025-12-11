import numpy as np
import pandas as pd
import os

def gaussian(x, mu, sig, amp):
    return amp * np.exp(-np.power(x - mu, 2.) / (2 * np.power(sig, 2.)))

def generate_hplc_data(output_path):
    time = np.linspace(0, 20, 500)
    # Unconjugated peak at 8 min, Conjugated peak at 12 min
    unconjugated = gaussian(time, 8, 0.5, 10)
    conjugated = gaussian(time, 12, 0.6, 150)
    noise = np.random.normal(0, 0.5, 500)
    absorbance = unconjugated + conjugated + noise
    
    df = pd.DataFrame({'Time_min': time, 'Absorbance_mAU': absorbance})
    df.to_csv(output_path, index=False)
    print(f"Generated {output_path}")

def generate_ms_data(output_path):
    # Masses for Antibody (150kDa) + Drug (1kDa)
    # D0, D1, D2, D3, D4
    masses = np.linspace(148000, 156000, 1000)
    intensity = np.zeros_like(masses)
    
    # Define peaks for drug loads
    drug_mass = 1000
    base_mass = 150000
    
    loads = [(0, 500), (1, 2000), (2, 8000), (3, 15000), (4, 4000)]
    
    for load, amp in loads:
        center = base_mass + (load * drug_mass)
        intensity += gaussian(masses, center, 200, amp)
        
    noise = np.random.normal(0, 10, 1000)
    intensity += noise
    intensity[intensity < 0] = 0
    
    df = pd.DataFrame({'Mass_Da': masses, 'Intensity': intensity})
    df.to_csv(output_path, index=False)
    print(f"Generated {output_path}")

def generate_iex_data(output_path):
    time = np.linspace(0, 30, 500)
    # Acidic, Main, Basic variants
    acidic = gaussian(time, 10, 0.8, 20)
    main = gaussian(time, 15, 0.8, 100)
    basic = gaussian(time, 18, 0.8, 15)
    
    absorbance = acidic + main + basic + np.random.normal(0, 0.2, 500)
    
    df = pd.DataFrame({'Time_min': time, 'Absorbance_mAU': absorbance})
    df.to_csv(output_path, index=False)
    print(f"Generated {output_path}")

if __name__ == "__main__":
    output_dir = "/Users/kalyanipande/Library/CloudStorage/GoogleDrive-kalyani.pande@stonybrook.edu/My Drive/Career/Bioconjugation/data"
    os.makedirs(output_dir, exist_ok=True)
    
    generate_hplc_data(os.path.join(output_dir, "hplc_data.csv"))
    generate_ms_data(os.path.join(output_dir, "ms_data.csv"))
    generate_iex_data(os.path.join(output_dir, "iex_data.csv"))
