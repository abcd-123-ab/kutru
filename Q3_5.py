n = int(input("Enter number of meetings: "))
meetings = []

for i in range(n):
    start, finish = map(int, input(f"Enter start and finish time for meeting {i + 1}: ").split())
    meetings.append((start, finish, i + 1))

meetings.sort(key=lambda x: x[1])

selected = []
last_finish = 0

for start, finish, number in meetings:
    if start >= last_finish:
        selected.append(number)
        last_finish = finish

print("Selected meetings:", selected)
print("Maximum number of meetings:", len(selected))
