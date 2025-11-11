import urllib.request

print("Mulai mengunduh...")

url = "https://upload.wikimedia.org/wikipedia/en/7/7d/Lenna_%28test_image%29.png"
output_path = "lenna.png"

# Tambahkan header agar tidak dianggap bot
headers = {"User-Agent": "Mozilla/5.0"}

req = urllib.request.Request(url, headers=headers)
with urllib.request.urlopen(req) as response:
    with open(output_path, "wb") as f:
        f.write(response.read())

print("Selesai! File disimpan sebagai:", output_path)
