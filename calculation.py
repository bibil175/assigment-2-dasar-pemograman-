length = float(input("masukan panjang ruang (m): "))
width = float(input("masukan lebar ruang (M): "))
height = float(input("masukan tinggi ruang (M): "))

wall_area = 2 * (length * height) + 2 * (width * height)
paint_coverage = 10 

paint_needed = wall_area / paint_coverage

print("total luas dinding: ", wall_area, "m2")
print("total kaleng cat yang dibutuhkan: ", paint_needed)