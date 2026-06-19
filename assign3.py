street = [("Peace Plaza", "Shopping Mall", 1998),
    ("Hope Hospital", "Hospital", 2005),
    ("Unity School", "School", 1995),
    ("Divine Bank", "Bank", 2015),
    ("Royal Hotel", "Hotel", 2002),
    ("City Church", "Church", 1988),
    ("Fresh Market", "Market", 2018),
    ("Green Estate", "Residential", 2010)]
print(street)
oldest = street[0]

for building in street:
    if building[2] < oldest[2]:
        oldest = building

print(oldest)
types = set()

for building in street:
    types.add(building[1])

print(types)
for building in street:
    if building[2] > 2000:
        print(building)
        current_year = 2026

total_age = 0

for building in street:
    age = current_year - building[2]
    total_age += age

average_age = total_age / len(street)

print(average_age)
print("====== STREET REPORT ======")

print("\nOldest Building:")
print(oldest)

print("\nBuilding Types:")
print(types)

print("\nBuildings Built After 2000:")

for building in street:
    if building[2] > 2000:
        print(building)

print("\nAverage Age:")
print(average_age)