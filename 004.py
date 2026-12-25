ls = [[1,2], [3,4], [5,6]]

li = []
for sublist in ls:
    for val in sublist:
        li.append(val)

print(li)
    
lt = [val for sublist in ls for val in sublist]
print(lt)
