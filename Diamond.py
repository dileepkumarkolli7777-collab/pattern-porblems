n = 5
for i in range(1,n+1):
    space = ''
    for j in range(n-i):
        space = space + ' '
    star = ''
    for k in range(1,i*2):
        star = star+'*'
    print(space+star)
for i in range(n-1,0,-1):
    space = ''
    for j in range(n-i):
        space = space + ' '
    star = ''
    for k in range(1,i*2):
        star = star+'*'
    print(space+star)


    