stack = []
expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}"
res = True

for i in expression1:
    if i in "{[()}]":
        stack.append(i)
    elif stack[-1] == '[':
        continue
    elif stack[-1] == ''

