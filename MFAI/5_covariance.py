import numpy as np

num_samples = int(input("Enter the number of samples (rows, N): "))
num_vars = int(input("Enter the number of variables/features (columns, p): "))

print(f"Enter the data row by row ({num_samples} rows, each with {num_vars} space-separated values):")
X = np.array([list(map(float, input(f"Sample {i + 1}: ").split())) for i in range(num_samples)])

if num_samples < 2:
    raise ValueError("Error: Covariance calculation requires at least 2 samples.")

if X.shape != (num_samples, num_vars):
    raise ValueError("Error: The dimensions do not match the entered shape.")

# 1. Calculate the mean of each variable (column-wise mean)
variable_means = np.mean(X, axis=0)

# 2. Center the dataset by subtracting the variable means from each column
X_centered = X - variable_means

# 3. Calculate the covariance matrix manually using matrix multiplication
# Formula for sample covariance: (X_centered^T * X_centered) / (N - 1)
cov_manual = np.dot(X_centered.T, X_centered) / (num_samples - 1)

# 4. Compare with NumPy's built-in covariance function 
# (rowvar=False specifies that columns represent variables and rows represent observations)
cov_numpy = np.cov(X, rowvar=False)

# Use np.allclose to check if both covariance matrices match
is_matching = np.allclose(cov_manual, cov_numpy)

# Display the results

print(f"Original Dataset X:\n{X}\n")
print(f"Mean of each variable:\n{variable_means}\n")
print(f"Centered Dataset:\n{X_centered}\n")
print(f"Manually Calculated Covariance Matrix:\n{cov_manual}\n")
print(f"NumPy Built-in Covariance Matrix (np.cov):\n{cov_numpy}\n")
print(f"Verification Result: Do the manual and NumPy covariance matrices match? {is_matching}")
print(f"{"It's a match" if is_matching else "It's different"}")