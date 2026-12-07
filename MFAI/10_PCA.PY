import numpy as np

# Get dataset dimensions from the user
num_samples = int(input("Enter the number of samples (rows, N): "))
num_vars = int(input("Enter the number of variables/features (columns, p): "))

print(f"Enter the data row by row ({num_samples} rows, each with {num_vars} space-separated values):")
X = np.array([list(map(float, input(f"Sample {i + 1}: ").split())) for i in range(num_samples)])

if num_samples < 2:
    raise ValueError("Error: PCA requires at least 2 samples.")

if X.shape != (num_samples, num_vars):
    raise ValueError("Error: The dimensions do not match the entered shape.")

# 1. Center the dataset (subtract mean of each feature)
X_mean = np.mean(X, axis=0)
X_centered = X - X_mean

# 2. Compute covariance matrix and perform Eigen-decomposition
cov_matrix = np.cov(X_centered, rowvar=False)

# Handle 1D covariance edge case if 1 feature is passed
if num_vars == 1:
    cov_matrix = np.array([[cov_matrix]])

eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

# 3. Sort eigenvalues and eigenvectors in descending order
sorted_indices = np.argsort(eigenvalues)[::-1]
sorted_eigenvalues = eigenvalues[sorted_indices]
sorted_eigenvectors = eigenvectors[:, sorted_indices]

# 4. Calculate Explained Variance Ratio and Cumulative Variance
total_variance = np.sum(sorted_eigenvalues)
explained_variance_ratio = sorted_eigenvalues / total_variance
cumulative_variance = np.cumsum(explained_variance_ratio)

# 5. Determine minimum components required to retain >= 95% variance
k = np.argmax(cumulative_variance >= 0.95) + 1
selected_eigenvectors = sorted_eigenvectors[:, :k]

# 6. Project original centered data onto selected Principal Components
X_reduced = np.dot(X_centered, selected_eigenvectors)

# 7. Reconstruct data back to original dimensions for comparison
X_reconstructed = np.dot(X_reduced, selected_eigenvectors.T) + X_mean

# Display Results
print("\n--- Principal Component Analysis (PCA) Summary ---")
print(f"Original Dataset X:\n{X}\n")
print(f"Explained Variance Ratio per Component:\n{explained_variance_ratio}\n")
print(f"Cumulative Variance Ratio:\n{cumulative_variance}\n")

print("--- Dimensionality Reduction Analysis ---")
print(f"Original Number of Features: {num_vars}")
print(f"Minimum Components for >= 95% Variance: {k}")
print(f"Retained Variance: {cumulative_variance[k - 1] * 100:.2f}%\n")

print(f"Reduced Dataset (Data projected onto top {k} PCs):\n{X_reduced}\n")
print(f"Reconstructed Data Representation:\n{X_reconstructed}\n")