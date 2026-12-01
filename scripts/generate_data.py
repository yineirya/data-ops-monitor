import csv
import random

random.seed(42)

first = ["Ana", "Luis", "Maria", "Jose", "Sofia", "Diego", "Camila", "Mateo", "Lucia", "Carlos"]
last = ["Garcia", "Lopez", "Martinez", "Rodriguez", "Perez", "Sanchez", "Ramirez", "Torres", "Flores", "Rivera"]
classes = ["Python 101", "Scratch Jr", "Roblox Studio", "Web Design", "Minecraft Mods"]

rows = []
for i in range(1, 1001):
    name = random.choice(first) + " " + random.choice(last)
    email = name.lower().replace(" ", ".") + str(i) + "@example.com"
    rows.append([1000 + i, name, email, random.choice(classes), "Spring 2026"])

for row in random.sample(rows, 15):
    row[2] = ""

for row in random.sample(rows, 15):
    if row[2]:
        row[2] = row[2].replace("@", "")

rows += [list(r) for r in random.sample(rows, 20)]
random.shuffle(rows)

with open("data/enrollments.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["student_id", "name", "email", "class", "semester"])
    writer.writerows(rows)

print("Wrote", len(rows), "rows to data/enrollments.csv")