hour_rate = float(input("masukan tarif per jam: "))
hours = float(input("masukan jumlah jam: "))
minutes = float(input("masukan jumlah per menit: "))

total_hours = hours + (minutes/ 60)
total_payment =total_hours * hour_rate

print("total payment: Rp", total_payment)