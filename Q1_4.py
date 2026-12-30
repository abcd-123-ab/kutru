def merge_sort(employees):
    if len(employees) <= 1:
        return employees

    mid = len(employees) // 2
    left = merge_sort(employees[:mid])
    right = merge_sort(employees[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i][2] <= right[j][2]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

employees = [
    (103, "Rahul", 55000),
    (101, "Ananya", 42000),
    (105, "Kiran", 68000),
    (102, "Deepak", 38000),
    (104, "Sneha", 75000)
]

sorted_employees = merge_sort(employees)

print("Employee records sorted by salary:")
for employee in sorted_employees:
    print("EmployeeID:", employee[0], "Name:", employee[1], "Salary:", employee[2])
