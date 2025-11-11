import cv2
from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

# --- Menampilkan gambar dengan matplotlib ---
img_cv = cv2.imread('lenna.png')
img_rgb = cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB)

plt.imshow(img_rgb)
plt.axis('off')
plt.title('Citra Lenna dengan Matplotlib')
plt.show()

# --- Menampilkan gambar dengan OpenCV ---
img_cv = cv2.imread('lenna.png')

print("Menampilkan dengan cv2.imshow:")
cv2.imshow("Citra Asli (OpenCV)", img_cv)
cv2.waitKey(0)
cv2.destroyAllWindows()

# --- Informasi citra ---
print(f"Tipe data: {img_cv.dtype}")
print(f"Dimensi (shape): {img_cv.shape}")
