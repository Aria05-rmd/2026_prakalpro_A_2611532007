
count = int(input("Banyak data:"))

student = {}

for i in range(count):
  data = input("Contributor (Nama Nominal) :").title().split()
  if data[0] in student:
    student[data[0]] = student[data[0]] + int(data[1])
  else:
    student[data[0]] = int(data[1])

total = 0
top = ""
most = 0

for name,nominal in student.items():
  print(f"{name:<10}:{student[name]}")
  total = total + nominal
  if nominal > most:
    most = nominal
    top = name
print("Total cash".ljust(15), ":", total)
print("Top contributor".ljust(15), ":", top)
  
