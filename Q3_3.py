n = int(input("Enter number of activities: "))
activities = []

for i in range(n):
    start, finish = map(int, input().split())
    activities.append((start, finish, i + 1))

activities.sort(key=lambda x: x[1])

selected = []
last_finish = 0

for start, finish, number in activities:
    if start >= last_finish:
        selected.append(number)
        last_finish = finish

print("Selected activities:", selected)
