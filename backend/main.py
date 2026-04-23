import time
import os

# Simulasi membaca env agar sesuai tugas
db_user = os.getenv('DB_USER')
db_name = os.getenv('DB_NAME')

print(f"Backend Python berhasil berjalan!")
print(f"Menyambung ke database {db_name} sebagai user {db_user}...")

# Loop agar container tidak langsung mati
while True:
    time.sleep(10)
