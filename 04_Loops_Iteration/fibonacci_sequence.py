#0 1 1 2 3 5 8...

n=int(input("Enter the numder of febonacci"))
if(n==1):
   f1=0
print(f1)

if(n==2):
   f1=0 
   f2=1
   print(f1,f2)
else:   
 f1=0
 f2=1
 print(f1,f2,ends=" ")
 for i in range(2,n):
   f3=f1+f2
   f1=f2 #f1=1
   f2=f3 #f2=1
   print(f3,ends=" ")
   
 