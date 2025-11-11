import cv2
import matplotlib.pyplot as plt

# 1. Membaca gambar
img_cv = cv2.imread('lenna.png')

# 2. Menampilkan tanpa konversi
plt.imshow(img_cv)
plt.title("Tampilan Tanpa Konversi (BGR)")
plt.axis('off')
plt.show()

# 3. Konversi BGR ke RGB
img_rgb = cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB)

# 4. Menampilkan setelah konversi
plt.imshow(img_rgb)
plt.title("Tampilan Setelah Konversi (RGB)")
plt.axis('off')
plt.show()
