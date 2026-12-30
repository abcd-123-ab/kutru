start = [1, 3, 0, 5, 8, 5]
finish = [2, 4, 6, 7, 9, 9]

activities = sorted(zip(start, finish, range(1, len(start) + 1)), key=lambda x: x[1])

selected = [activities[0]]
last_finish = activities[0][1]

for activity in activities[1:]:
    if activity[0] >= last_finish:
        selected.append(activity)
        last_finish = activity[1]

print("Selected activities:", [a[2] for a in selected])
print("Maximum number of activities:", len(selected))
