base_salary = 5000000
allowance = 750000

bpjs = 0.02 * base_salary
tax = 0.05 * base_salary

net_salary = base_salary + allowance - (bpjs + tax)

print("gaji bersih: Rp", net_salary)