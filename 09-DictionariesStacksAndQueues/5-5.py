paragraph = "cat dog mouse cat rat cat mouse"
paragraph = paragraph.split()
result = {}

for i in paragraph:
    result[i] = 0
    for y in paragraph:
        if i == y: result[i] += 1
print(result)

