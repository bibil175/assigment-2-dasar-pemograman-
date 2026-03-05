import math

people = int(input("masukan jumlah orang dalam rumah: "))

water_per_person = 2.5
days = 7
gallon_capacity = 19
price_per_gallon = 19000

total_weekly_liters = people * water_per_person * days
gallon_needed = math.ceil(total_weekly_liters / gallon_capacity)
total_budget = gallon_needed * price_per_gallon 

print("total kebutuhan air per minggu: ", total_weekly_liters, "liter")
print("jumlah galon yang harus dibeli: ", gallon_needed)
print("total biaya: Rp", total_budget)
