import os
import time
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image


# ==========================================================
# DAY 10 - STRETCH TASKS: EIGENVALUES AND SVD
# ==========================================================

np.random.seed(42)


# ----------------------------------------------------------
# COMMON FUNCTION: LOW-RANK SVD
# ----------------------------------------------------------


def low_rank_svd(matrix, k):
    U, S, Vt = np.linalg.svd(matrix, full_matrices=False)
    result = U[:, :k] @ np.diag(S[:k]) @ Vt[:k, :]
    return result, S


# ----------------------------------------------------------
# TASK 1: COLOUR IMAGE COMPRESSION
# ----------------------------------------------------------


def task1_colour_compression():
    print("\nTASK 1: COLOUR IMAGE COMPRESSION")

    if os.path.exists("input.jpg"):
        image = Image.open("input.jpg").convert("RGB")
        image = image.resize((256, 256))
        original = np.array(image, dtype=float)
    else:
        print("input.jpg not found. Creating sample image.")

        x = np.linspace(0, 255, 256)
        X, Y = np.meshgrid(x, x)

        original = np.stack([X, Y, (X + Y) / 2], axis=2)

    k = 30
    channels = []

    for i in range(3):
        reconstructed, singular_values = low_rank_svd(original[:, :, i], k)
        channels.append(reconstructed)

    compressed = np.stack(channels, axis=2)
    compressed = np.clip(compressed, 0, 255).astype(np.uint8)

    print("Original image shape:", original.shape)
    print("Compressed image shape:", compressed.shape)
    print("Singular values kept per channel:", k)
    print("Total singular values kept:", 3 * k)

    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.imshow(original.astype(np.uint8))
    plt.title("Original Colour Image")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(compressed)
    plt.title("Compressed Colour Image")
    plt.axis("off")

    plt.tight_layout()
    plt.show()


# ----------------------------------------------------------
# TASK 2: TINY RECOMMENDER SYSTEM
# ----------------------------------------------------------


def task2_recommender():
    print("\nTASK 2: TINY RECOMMENDER SYSTEM")

    # 0 represents a missing rating
    ratings = np.array(
        [[5, 4, 0, 1], [4, 0, 2, 1], [0, 5, 4, 2], [1, 2, 5, 4], [2, 1, 4, 5]],
        dtype=float,
    )

    print("Original ratings matrix:")
    print(ratings)

    # Calculate each movie's average using known ratings
    filled = ratings.copy()

    for j in range(ratings.shape[1]):
        known = ratings[:, j][ratings[:, j] != 0]
        average = np.mean(known)
        filled[ratings[:, j] == 0, j] = average

    print("\nMatrix after filling missing ratings:")
    print(np.round(filled, 2))

    # SVD low-rank reconstruction
    k = 2
    predicted, singular_values = low_rank_svd(filled, k)

    predicted = np.clip(predicted, 1, 5)

    print("\nPredicted ratings using SVD:")
    print(np.round(predicted, 2))

    print("\nMissing rating predictions:")

    for i in range(ratings.shape[0]):
        for j in range(ratings.shape[1]):
            if ratings[i, j] == 0:
                print(f"User {i + 1}, Movie {j + 1}: " f"{predicted[i, j]:.2f}")

    plt.figure(figsize=(9, 4))

    plt.subplot(1, 2, 1)
    plt.imshow(ratings, cmap="viridis", vmin=0, vmax=5)
    plt.title("Original Ratings")
    plt.colorbar()

    plt.subplot(1, 2, 2)
    plt.imshow(predicted, cmap="viridis", vmin=0, vmax=5)
    plt.title("SVD Predicted Ratings")
    plt.colorbar()

    plt.tight_layout()
    plt.show()


# ----------------------------------------------------------
# TASK 3: SVD AS A DENOISER
# ----------------------------------------------------------


def task3_denoising():
    print("\nTASK 3: SVD DENOISING")

    # Create clean low-rank data
    A = np.random.randn(100, 5)
    B = np.random.randn(5, 100)

    clean = A @ B

    # Add random noise
    noise = np.random.normal(0, 2, clean.shape)
    noisy = clean + noise

    # Keep only top singular values
    k = 5
    denoised, singular_values = low_rank_svd(noisy, k)

    clean_error = np.mean((clean - noisy) ** 2)
    denoised_error = np.mean((clean - denoised) ** 2)

    print("Mean squared error before denoising:", round(clean_error, 4))
    print("Mean squared error after denoising:", round(denoised_error, 4))

    plt.figure(figsize=(12, 4))

    plt.subplot(1, 3, 1)
    plt.imshow(clean, cmap="gray")
    plt.title("Clean Matrix")
    plt.colorbar()

    plt.subplot(1, 3, 2)
    plt.imshow(noisy, cmap="gray")
    plt.title("Noisy Matrix")
    plt.colorbar()

    plt.subplot(1, 3, 3)
    plt.imshow(denoised, cmap="gray")
    plt.title("Denoised Matrix")
    plt.colorbar()

    plt.tight_layout()
    plt.show()


# ----------------------------------------------------------
# TASK 4: SVD VS EIGENVALUE TIMING
# ----------------------------------------------------------


def task4_timing():
    print("\nTASK 4: SVD VS EIGENVALUE TIMING")

    n = 1000

    A = np.random.randn(n, n)

    # Symmetric matrix for eigenvalue decomposition
    symmetric = (A + A.T) / 2

    # Warm-up
    np.linalg.svd(A, full_matrices=False)
    np.linalg.eigvalsh(symmetric)

    # Repeat for more reliable timing
    repeats = 3

    start = time.perf_counter()

    for _ in range(repeats):
        np.linalg.svd(A, full_matrices=False)

    svd_time = (time.perf_counter() - start) / repeats

    start = time.perf_counter()

    for _ in range(repeats):
        np.linalg.eigvalsh(symmetric)

    eigen_time = (time.perf_counter() - start) / repeats

    print(f"SVD average time: {svd_time:.4f} seconds")
    print(f"Symmetric eigenvalue average time: {eigen_time:.4f} seconds")

    if svd_time > eigen_time:
        print("SVD was slower in this experiment.")
    else:
        print("Symmetric eigenvalue decomposition was slower in this experiment.")

    print("Timing depends on hardware and numerical libraries.")


# ----------------------------------------------------------
# TASK 5: COMPARE SINGULAR VALUES OF THREE IMAGES
# ----------------------------------------------------------


def task5_singular_value_comparison():
    print("\nTASK 5: SINGULAR VALUE COMPARISON")

    size = 100

    # Image 1: Smooth gradient
    x = np.linspace(0, 255, size)
    X, Y = np.meshgrid(x, x)
    gradient = (X + Y) / 2

    # Image 2: Photo or sample image
    if os.path.exists("input.jpg"):
        photo = Image.open("input.jpg").convert("L")
        photo = photo.resize((size, size))
        photo = np.array(photo, dtype=float)
    else:
        print("input.jpg not found. Using a sample patterned image.")
        photo = 100 + 50 * np.sin(X / 10) + 50 * np.cos(Y / 15)

    # Image 3: Random noise
    random_noise = np.random.randint(0, 256, (size, size)).astype(float)

    images = {
        "Gradient": gradient,
        "Photo / Sample": photo,
        "Random Noise": random_noise,
    }

    plt.figure(figsize=(10, 5))

    for name, matrix in images.items():
        U, S, Vt = np.linalg.svd(matrix, full_matrices=False)

        plt.plot(S, label=name)

        print(f"\n{name}")
        print("First 5 singular values:", np.round(S[:5], 2))

    plt.title("Singular Value Comparison")
    plt.xlabel("Singular Value Index")
    plt.ylabel("Singular Value")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    print("\nObservation:")
    print("A smooth gradient usually has low-rank structure.")
    print("A detailed photo has a more gradual singular-value decay.")
    print("Random noise usually spreads energy across many singular values.")


# ----------------------------------------------------------
# MAIN PROGRAM
# ----------------------------------------------------------

if __name__ == "__main__":

    print("=" * 55)
    print("DAY 10 - ALL OPTIONAL STRETCH TASKS")
    print("=" * 55)

    task1_colour_compression()
    task2_recommender()
    task3_denoising()
    task4_timing()
    task5_singular_value_comparison()

    print("\n" + "=" * 55)
    print("ALL FIVE STRETCH TASKS COMPLETED")
    print("=" * 55)
