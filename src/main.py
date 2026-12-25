
import csv
import os
from collections import Counter

# 1. Doc du lieu log
du_lieu = []

with open("data/network_logs.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for dong in reader:
        du_lieu.append(dong)

print("TONG SO SU KIEN:", len(du_lieu))

# 2. Thong ke IP nguon
thong_ke_ip = Counter()

for dong in du_lieu:
    thong_ke_ip[dong["source_ip"]] += 1

# 3. Thong ke giao thuc
thong_ke_protocol = Counter()

for dong in du_lieu:
    thong_ke_protocol[dong["protocol"]] += 1

# 4. Thong ke trang thai
thong_ke_action = Counter()

for dong in du_lieu:
    thong_ke_action[dong["action"]] += 1

# 5. Dem so lan DENIED theo IP
dem_denied = Counter()

for dong in du_lieu:
    if dong["action"] == "DENIED":
        dem_denied[dong["source_ip"]] += 1

# 6. Tao danh sach can kiem tra
can_kiem_tra = []

for ip, so_luong in dem_denied.items():
    if so_luong >= 5:
        can_kiem_tra.append((ip, so_luong))

# 7. In ket qua
print("\nTHONG KE IP NGUON:")
for ip, so_luong in thong_ke_ip.most_common():
    print(ip, ":", so_luong)

print("\nTHONG KE GIAO THUC:")
for protocol, so_luong in thong_ke_protocol.items():
    print(protocol, ":", so_luong)

print("\nTHONG KE TRANG THAI:")
for action, so_luong in thong_ke_action.items():
    print(action, ":", so_luong)

print("\nCAC IP CAN KIEM TRA:")
if len(can_kiem_tra) == 0:
    print("Khong co IP nao vuot nguong.")
else:
    for ip, so_luong in can_kiem_tra:
        print(ip, "- DENIED:", so_luong)

# 8. Luu bao cao
os.makedirs("reports", exist_ok=True)

with open("reports/analysis_report.txt", "w",
          encoding="utf-8") as file:

    file.write("NETWORK LOG ANALYSIS REPORT\n")
    file.write("===========================\n")

    file.write("\nTong so su kien: " + str(len(du_lieu)))

    file.write("\n\nTHONG KE IP NGUON:\n")
    for ip, so_luong in thong_ke_ip.most_common():
        file.write(ip + ": " + str(so_luong) + "\n")

    file.write("\nTHONG KE GIAO THUC:\n")
    for protocol, so_luong in thong_ke_protocol.items():
        file.write(protocol + ": " + str(so_luong) + "\n")

    file.write("\nTHONG KE TRANG THAI:\n")
    for action, so_luong in thong_ke_action.items():
        file.write(action + ": " + str(so_luong) + "\n")

    file.write("\nCAC IP CAN KIEM TRA:\n")
    for ip, so_luong in can_kiem_tra:
        file.write(ip + " - DENIED: " + str(so_luong) + "\n")

print("\nDa luu bao cao tai reports/analysis_report.txt")
