def f(arr): 
    res = []
    for lists in arr: 
        for num in lists: res.append(num)
    return res



print(f([[2,1], [2,3]]))