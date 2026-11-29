A=[[1,5,8],[4,6,7],[7,2,3]]
B=[[4,5,6],[8,9,1],[3,5,6]]
R=[[0,0,0],[0,0,0],[0,0,0]]

for i in range (len(A)):
    for j in range(len(A[0])):
      R[i][j]=A[i][j]+B[i][j]
 
for i in R:
    print(i)









#print(A)  
#print(len(A)) #outer loop
#print(len(A[0])) #inner loop