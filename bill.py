total_bill = float(input("masukan total tagihan: "))
people = int(input("masukan jumlah orang: "))

tax =0.10 * total_bill
total_after_tax = total_bill + tax
per_person = total_after_tax / people

print("tota setelah pajak: Rp", total_after_tax)
print("bayar per orang: Rp", per_person)