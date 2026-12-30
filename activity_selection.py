def activity_selection(start,finish):
    activities = list(zip(start,finish))
    activities.sort(key = lambda x:x[1])

    selected = []
    end_values = 0

    for s,f in activities:
        if s >= end_values:
            selected.append((s,f))
            print("After selection :" , selected)
            end_values = f
    
    return selected
start = [1 , 3 , 0 , 5 , 8 , 5]
finish = [2 , 4 , 6 , 7 , 9 , 9]

result = activity_selection(start , finish)
print("selected activity:",result)
print("total activity:",len(result))
print("-"*50)














# def activity_selection(start,finish):
#     activities = list(zip(start,finish))
#     activities.sort(key = lambda x:x[1])
#     selected = []
#     end_values = 0

#     for s,f in activities:
#         if s >= end_values:
#             selected.append((s,f))
#             print("after selection:",selected)
#             end_values = f
#     return selected
# start = [1 , 3 , 0 , 5 , 8 , 5]
# finish = [2 , 4 , 6 , 7 , 9 , 9]
# result = activity_selection(start,finish)