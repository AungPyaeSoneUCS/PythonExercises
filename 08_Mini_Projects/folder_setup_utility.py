import os

#cmd = 'md ' # make directory
cmd = 'rd ' # remove directory

folder = 'Class'

cmd = cmd + folder

for i in range(10) :
    cmd1=""
    cmd1 += cmd+str(i)
    os.system(cmd1)
