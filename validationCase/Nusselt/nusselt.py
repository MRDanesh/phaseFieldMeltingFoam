import glob
import pandas as pd
import matplotlib.pyplot as plt

H = 1
kappa = 10**-6

# File pattern for dataset files
file_pattern = "data_*.csv"  # Adjust this if the naming pattern changes

# Lists to store time and calculated Nusselt numbers
times = []
nusselts = []

# Loop through all matching files
for file_name in glob.glob(file_pattern):
    try:
        # Load the CSV data
        data = pd.read_csv(file_name)
        
        # Ensure the file has enough columns
        if data.shape[1] < 6:
            print(f"File {file_name} does not have enough columns.")
            continue
        
        # Extract time (assume it's the first column)
        time = data.iloc[0, 0] * (kappa/H)   # Taking the first value in the time column
        
        # Calculate mean temperature (6th column, index 5)
        mean_temp = data.iloc[:, 5].mean()
        
        # Calculate Nusselt number
        nusselt = -mean_temp 

        # Store results
        times.append(time)
        nusselts.append(nusselt)
    
    except Exception as e:
        print(f"Error processing file {file_name}: {e}")
        continue

# Sort data by time for plotting
sorted_indices = sorted(range(len(times)), key=lambda i: times[i])
times = [times[i] for i in sorted_indices]
nusselts = [nusselts[i] for i in sorted_indices]

# Plot the results
plt.figure(figsize=(10, 6))
plt.plot(times, nusselts, marker='o', linestyle='-', label='Nusselt Number')
plt.xlabel('Time')
plt.ylabel('Nusselt Number')
plt.title('Time vs Nusselt Number')
plt.grid(True)
plt.legend()
plt.show()
