F=open("Assembly_Code.txt","r")
L=[]
for i in F.readlines():
    L.append(i.split())
F.close()
binary = lambda n: n%2 if n==1 else binary(n//2)*10 + n%2
integer = lambda n,ans=0,c=0: ans if len(n)==0 else integer(n[:-1],ans+((2**c)*int(n[-1])),c+1) 
d={}
d['NOP'] = '00000000000000000000'
d['LOAD MQ'] = '00001010'
d['LOAD'] = '00000001'
d['STOR'] = '00100001'
d['STOR(0:19)'] = '00010010'
d['STOR(20:39)'] = '00010011'
d['JUMP(0:19)'] = '00001101'
d['JUMP(20:39)'] = '00001110'
d['JUMP+(0:19)'] = '00001111'
d['JUMP+(20:39)'] = '00010000'
d['ADD'] = '00000101'
d['SUB'] = '00000110'
d['MUL'] = '00001011'
d['DIV'] = '00001100'
d['MAX'] = '10000000'
d['MIN'] = '10000001'
d['LTHAN0'] = '10000010'
d['MULT'] = '10000011'
d['EQ0'] = '10000100'
Main_memory=[]
for i in L:
    s=''
    for j in i:
        #print(j)
        if j.isdecimal():
            a = str(binary(int(j)))
            a = '000000000000' + a
            s = s + a[-12:]
        else: s = s + d[j]
    Main_memory.append(list(map(int,s)))
