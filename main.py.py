students = {}
for i in range(5):
    name = input("Enter students name: ")
    num_subject = int(input("Number of subjects: "))
    students[name] = {}

    for j in range(num_subject):
      subject = input("Enter subject name: ")
      score = int(input("Enter score: "))
      students[name][subject] = score

total = 0
count = 0

for student in students:
    for subjects in students[student]:
        total += students[student][subject]
        count += 1

average = total / count

highest_score = 0
top_student = ""
for student in students:
    for subject in students[student]:
        score = students[student][subject]
        if score > highest_score:
            highest_score = score
            top_student = student

print("Top student:" , top_student)
print("Highest score:" , highest_score)

for student in students:
    print(student, ":", students[student])
