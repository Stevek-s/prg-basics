def f(arr):
    min = arr[0][0]
    column = -1
    row = -1
    for lists in range(len(arr)):
        for num in range(len(arr[lists])):
            if min > arr[lists][num]: 
                min = arr[lists][num]
                column = num
                row = lists
    return True if column == row else False




print(f([[5,4], [5,3]]))