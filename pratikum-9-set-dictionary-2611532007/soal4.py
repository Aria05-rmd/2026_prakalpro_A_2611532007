data = input("Masukkan absensi: ").split()
data_ = input("Masukkan jumlah tugas yang dikumpulkan: ").split()

absensi = set(data)
tugas = set(data_)

submitted = len(tugas)
not_submit =len(absensi)-len(tugas)

print(f"submited: {submitted}")
print(f"not submitted: {not_submit}")
for sub in absensi - tugas:
    print(sub)