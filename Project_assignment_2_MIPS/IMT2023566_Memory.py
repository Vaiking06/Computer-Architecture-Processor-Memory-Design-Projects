f = open("instruction_memory.txt","r") #add name of file accordingly
L=f.readlines()
f.close()
Instruction_Memory=[]
for i in L:
    Instruction_Memory.append(list(map(int,list(i[0:8]))))
    Instruction_Memory.append(list(map(int,list(i[8:16]))))
    Instruction_Memory.append(list(map(int,list(i[16:24]))))
    Instruction_Memory.append(list(map(int,list(i[24:32]))))
#for i in Instruction_Memory:
    #print(i)
f = open("data_memnory.txt","r")  #add name of file accordingly
L=f.readlines()
f.close()
DataMemory=[]
for i in L:
    DataMemory.append(list(map(int,list(i[0:8]))))
    DataMemory.append(list(map(int,list(i[8:16]))))
    DataMemory.append(list(map(int,list(i[16:24]))))
    DataMemory.append(list(map(int,list(i[24:32]))))
#for i in DataMemory:
    #print(i)
