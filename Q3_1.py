n = int(input("Enter number of activities: "))
activities = []

for i in range(n):
    start, finish = map(int, input(f"Enter start and finish time for activity {i + 1}: ").split())
    activities.append((start, finish, i + 1))

activities.sort(key=lambda x: x[1])

selected = [activities[0]]
last_finish = activities[0][1]

for activity in activities[1:]:
    if activity[0] >= last_finish:
        selected.append(activity)
        last_finish = activity[1]

print("Maximum number of activities:", len(selected))
print("Selected activities:", [a[2] for a in selected])
