import cv2
import matplotlib.pyplot as plt

# --- Metode 1: Langsung baca dalam mode grayscale ---
img_gray1 = cv2.imread('lenna.png', cv2.IMREAD_GRAYSCALE)

# --- Metode 2: Konversi dari gambar berwarna ---
img_cv = cv2.imread('lenna.png')  # baca gambar warna biasa
img_gray2 = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

# --- Tampilkan kedua hasil ---
plt.figure(figsize=(10,5))

# Tampilan Metode 1
plt.subplot(1, 2, 1)
plt.imshow(img_gray1, cmap='gray')
plt.title("Metode 1: IMREAD_GRAYSCALE")
plt.axis('off')

# Tampilan Metode 2
plt.subplot(1, 2, 2)
plt.imshow(img_gray2, cmap='gray')
plt.title("Metode 2: cvtColor BGR2GRAY")
plt.axis('off')

plt.show()

# --- Cetak dimensi salah satu gambar grayscale ---
print(f"Dimensi gambar grayscale: {img_gray1.shape}")
