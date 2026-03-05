distance = float(input("masukan jarak perjalanan (km): "))
fuel_efficiency = 40   
fuel_price = 13000

fuel_needed = distance / fuel_efficiency
total_cost = fuel_needed * fuel_price

print("total biaya bahan bakar: Rp", total_cost)