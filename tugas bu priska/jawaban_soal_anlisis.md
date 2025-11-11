1.Perbedaan Tampilan

Saat menggunakan cv2_imshow(), gambar akan ditampilkan dengan warna yang benar, karena OpenCV membaca citra dalam format BGR (Blue–Green–Red) dan juga menampilkannya dengan format yang sama.

Sedangkan jika menampilkan citra langsung dengan plt.imshow() tanpa konversi, warnanya akan terlihat salah atau kebiruan/keunguan. Hal ini karena Matplotlib menampilkan gambar dengan format RGB (Red–Green–Blue).

Jadi perbedaan tersebut terjadi karena urutan channel warna berbeda antara OpenCV dan Matplotlib.

2️. Struktur Data Citra (NumPy)

Pada citra berwarna, .shape biasanya menghasilkan nilai seperti (512, 512, 3).
Artinya:

512 = tinggi (jumlah baris piksel)

512 = lebar (jumlah kolom piksel)

3 = jumlah kanal warna (B, G, R)

Pada citra grayscale, .shape biasanya (512, 512).
Artinya gambar hanya punya 1 kanal (keabuan), bukan tiga warna.

Kesimpulan:
Perbedaan jumlah dimensi terjadi karena gambar berwarna memiliki tiga channel warna (BGR), sedangkan grayscale hanya satu channel intensitas cahaya.

3. Fungsi Pustaka

Pertanyaan:

Berdasarkan materi BAB 2, sebutkan 2 pustaka (selain OpenCV, NumPy, dan Matplotlib) dan jelaskan satu contoh kasus di mana Anda akan memilih untuk menggunakan masing-masing pustaka tersebut!

Jawaban:

Pillow (PIL)

Fungsi: Manipulasi gambar sederhana (rotasi, resize, filter, format konversi).

Contoh kasus: Membuat aplikasi yang otomatis mengubah ukuran (resize) semua foto ke ukuran 256×256 sebelum diunggah ke server.

scikit-image

Fungsi: Pemrosesan citra tingkat lanjut (deteksi tepi, segmentasi, morfologi, dll).

Contoh kasus: Menggunakan segmentasi objek untuk mendeteksi area tertentu pada citra medis.

4. Perintah Dasar

cv2.imread(path, flag)
→ Membaca gambar dari file. flag bisa digunakan untuk membaca dalam mode warna atau grayscale.
Contoh: cv2.IMREAD_GRAYSCALE

cv2.cvtColor(img, code)
→ Mengubah color space dari suatu gambar.
Contoh: cv2.COLOR_BGR2RGB (mengubah urutan channel warna), atau cv2.COLOR_BGR2GRAY (ke grayscale).

cv2.imwrite(filename, img)
→ Menyimpan citra ke file baru di komputer.
Contoh: Menyimpan hasil grayscale ke file lenna_gray.png.