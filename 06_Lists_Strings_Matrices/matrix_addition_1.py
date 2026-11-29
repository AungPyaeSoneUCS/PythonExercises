A=[[1,2,3],[4,5,6],[7,8,9]]
B=[[1,2,3],[4,5,6],[7,8,9]]

result=[[0,0,0],[0,0,0],[0,0,0]]

for i in range(len(A)): #3
    print(i)
    for j in range(len(A[0])): #3
      result[i][j]=A[i][j]+B[i][j]
for i in result:
    print(i)  



