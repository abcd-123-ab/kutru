n = int(input("Enter number of classes: "))
classes = []

for i in range(n):
    start, finish = map(int, input(f"Enter start and finish time for class {i + 1}: ").split())
    classes.append((start, finish, i + 1))

classes.sort(key=lambda x: x[1])

selected = []
last_finish = 0

for start, finish, number in classes:
    if start >= last_finish:
        selected.append(number)
        last_finish = finish

print("Classes scheduled:", selected)
print("Maximum classes:", len(selected))
