
marks=[90,66,78,40,88,90]
status=1 # 1-pass the exam, 0-fail the exam
print('status: '+ str(status))

for m in marks :
    if m>=40 :
        print(str(m) + ' pass')
    else : 
        print(str(m) +' fail')
        status=0
        print('status: '+ str(status))


if status==0:
    print('fail the exam')
else :
    print('pass the exam')


    