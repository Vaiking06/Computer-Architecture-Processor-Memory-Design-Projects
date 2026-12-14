def list_string(L): #Converts integer list to string
    s = list(map(str,L))
    return ''.join(s)
def integer(n,ans=0,c=0): #converts binary string or list to integer
    if len(n)==0:
        return ans
    elif len(n)==1:
        return integer(n[:-1],ans-((2**c)*int(n[-1])),c+1)
    else:
        return integer(n[:-1],ans+((2**c)*int(n[-1])),c+1)
def integer_nocomp(n,ans=0,c=0):
    if len(n)==0:
        return ans
    else:
        return integer_nocomp(n[:-1],ans+((2**c)*int(n[-1])),c+1)
def binary(n,size): #converts integer to 2's complement binary (List)
    recurse = lambda n: [n] if n<=1 else recurse(n//2) + [n%2]
    L = recurse(abs(n))
    if n<0:
        for i in range(len(L)):
            if L[i]==1: L[i]=0
            else: L[i]=1
        a = recurse(integer(L)+1)
        L[-len(a):]=a
        ans = [1]*size
    else:
        ans = [0]*size
    ans[-len(L):]=L
    return ans
def isint(n):
    for i in range(len(n)):
        if (not n[i].isdecimal()) and (i!=0 or n[i]!='-'):
            return False
    return True
def ctrlset(D,L):
    for i in range(0,len(L),2):
        D[L[i]]=L[i+1]
    return D
addr = {}
for i in range(1000): addr[268500992+i]=i
addrins={}
for i in range(200): addrins[4194304+i]=i
from IMT2023566_Memory import DataMemory
Data_Memory=DataMemory
Register_File=[]
for i in range(32): Register_File.append(binary(0,32))
from IMT2023566_Memory import Instruction_Memory
I_M=Instruction_Memory
Jtype="000010"
Itype=["001000","001100","001101","100011","101011","100000","101000","000100","000101","001010","001111"]
Rtype="000000"
pseudo="011100"
PC=0
number_of_bytes = len(I_M)
def Instruction_Fetch(PC):
    print("INSTRUCTION FETCH STAGE")
    L = I_M[PC] + I_M[PC + 1] + I_M[PC + 2] + I_M[PC + 3]
    print(f'Instruction {PC//4 + 1} is Fetched')
    print("The instruction is", list_string(L))
    print()
    return L
def Instruction_Decode(instruction):
    print("INSTRUCTION DECODE STAGE")
    def J_Type(instruction):
        print("It is a J type instruction")
        d={}
        d["type"] = "Jtype"
        d["address"] = instruction[6:]  
        return d
    def I_Type(instruction):
        print("It is an I type instruction")
        d={}
        d["type"] = "Itype"
        d["rs"] = instruction[6:11]
        d["rt"] = instruction[11:16]
        d["imm"] = instruction[16:]
        return d
    def R_Type(instruction):
        print("It is an R type instruction")
        d={}
        d["type"] = "Rtype"
        d["rs"] = instruction[6:11]
        d["rt"] = instruction[11:16]
        d["rd"] = instruction[16:21]
        d["shamt"] = instruction[21:26]
        d["funct"] = list_string(instruction[26:])
        return d
    def P_Type(instruction):
        print("It is a Pseudo instruction")
        d={}
        d["type"]="pseudo"
        d["rs"] = instruction[6:11]
        d["rt"] = instruction[11:16]
        d["rd"] = instruction[16:21]
        d["shamt"] = instruction[21:26]
        d["funct"] = list_string(instruction[26:])
        return d
    def NOP(instruction):
        print("It is a NOP")
        return {"type":"NOP"}
    s = list_string(instruction[:6])
    if sum(instruction)==0:
        ans = NOP(instruction)
    elif s == pseudo:
        ans = P_Type(instruction)
    elif s == Jtype:
        ans = J_Type(instruction)
    elif s == Rtype:
        ans = R_Type(instruction)
    elif s in Itype:
        ans = I_Type(instruction)
        ans["opcode"] = s
    print()
    return ans 
def Instruction_Execute(D):
    print("INSTRUCTION EXECUTE STAGE")
    global PC
    def exe_J(dictionary):
        print("Jump is executed")
        global PC
        PC = addrins[integer_nocomp(dictionary["address"]+[0,0])]-4
        print("PC value is updated to",PC)
        d=ctrlset(dictionary,["MemAccess",False,"Writeback",False,"MemRd",False,"MemWr",False,"RegWr",False])
        return d
    def exe_I(dictionary):
        global PC
        def addi(dictionary):
            print("addi is execuuted")
            a = integer(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(dictionary["imm"])
            addval = a + b
            print(f'{addval} = {a} + {b}')
            dictionary["RegWrVal"]=addval
            dictionary["RegWrLoc"]=integer_nocomp(dictionary["rt"])
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        def lw(dictionary):
            print("lw is execuuted")
            a = integer_nocomp(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(dictionary["imm"])
            load_value = a + b
            print(f'{load_value} = {a} + {b}')
            dictionary["MemRdLoc"] = load_value
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rt"])
            d = ctrlset(dictionary,["MemAccess",True,"Writeback",True,"MemRd",True,"MemWr",False,"RegWr",True])
            return d
        def sw(dictionary):
            print("sw is executed")
            a = integer_nocomp(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(dictionary["imm"])
            store_loc = a + b
            print(f'{store_loc} = {a} + {b}')
            dictionary["MemWrLoc"] = store_loc
            dictionary["MemWrVal"] = integer(Register_File[integer_nocomp(dictionary["rt"])])
            d = ctrlset(dictionary,["MemAccess",True,"Writeback",False,"MemRd",False,"MemWr",True,"RegWr",False])
            return d
        def beq(dictionary):
            print("beq is executed")
            global PC
            a = integer(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(Register_File[integer_nocomp(dictionary["rt"])])
            print(f'{a} and {b} are compared')
            if a==b:
                PC = PC + integer(dictionary["imm"]+[0,0])
                print(f'instruction {PC//4 + 1} must be fetched')
            else:
                print("No branch because registers are not equal")
            d=ctrlset(dictionary,["MemAccess",False,"Writeback",False,"MemRd",False,"MemWr",False,"RegWr",False])
            return d
        def bne(dictionary):
            print("bne is executed")
            global PC
            a = integer(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(Register_File[integer_nocomp(dictionary["rt"])])
            print(f'{a} and {b} are compared')
            if a!=b:
                PC = PC + integer(dictionary["imm"]+[0,0])
                print(f'instruction {PC//4 + 1} must be fetched')
            else:
                print("No branch because registers are equal")
            d=ctrlset(dictionary,["MemAccess",False,"Writeback",False,"MemRd",False,"MemWr",False,"RegWr",False])
            return d
        def stli(dictionary):
            print("stli is executed")
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rt"])
            a = integer(Register_File(integer_nocomp(dictionary["rs"])))
            b = integer(dictionary["imm"])
            print(f'{a} and {b} are compared')
            if a<b:
                dictionary["RegWrVal"] = 1
            else:
                dictionary["RegWrVal"] = 0
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        def lui(dictionary):
            print("lui is executed")
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rt"])
            extend = [0]*16
            load_value = integer(Register_File[integer(dictionary["rs"])]) + integer(dictionary["imm"] + extend)
            #lv = Data_Memory(load_value)
            #lv = lv[16:] + [0]*16
            dictionary["RegWrVal"] = load_value
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        if dictionary["opcode"] == "001000":
            return addi(dictionary)
        elif dictionary["opcode"] == "100011":
            return lw(dictionary)
        elif dictionary["opcode"] == "101011":
            return sw(dictionary)
        elif dictionary["opcode"] == "000100":
            return beq(dictionary)
        elif dictionary["opcode"] == "000101":
            return bne(dictionary)
        elif dictionary["opcode"] == "001010":
            return slti(dictionary)
        elif dictionary["opcode"] == "001111":
            return lui(dictionary)
    def exe_R(dictionary):
        def add(dictionary):
            print("add is executed")
            a = integer(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(Register_File[integer_nocomp(dictionary["rt"])])
            addval = a + b
            print(f'{addval} = {a} + {b}')
            dictionary["RegWrVal"] = addval
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rd"])
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        def sub(dictionary):
            print("sub is executed")
            a = integer(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(Register_File[integer_nocomp(dictionary["rt"])])
            sub_val = a-b
            print(f'{sub_val} = {a} - {b}')
            dictionary["RegWrVal"] = sub_val
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rd"])
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        def andl(dictionary):
            print("and is executed")
            a = integer(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(Register_File[integer_nocomp(dictionary["rt"])])
            result = int(bool(a and b))
            print(f'{a} and {b} is {result}')
            dictionary["RegWrVal"] = result
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rd"])
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        def orl(dictionary):
            print("or is executed")
            a = integer(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(Register_File[integer_nocomp(dictionary["rt"])])
            result = int(bool(a or b))
            print(f'{a} or {b} is {result}')
            dictionary["RegWrVal"] = result
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rd"])
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        def sll(dictionary):
            print("sll is executed")
            shift = integer_nocomp(dictionary["shamt"])
            rt_value = Register_File[integer_nocomp(dictionary["rt"])]
            a = list_string(rt_value)
            print(f'{a} must be shifted left by {shift} amount')
            sll_val = rt_value[shift:] + ([0]*shift)
            print(list_string(sll_val))
            dictionary["RegWrVal"] = integer(sll_val)
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rd"])
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        def srl(dictionary):
            print("srl is executed")
            shift = integer_nocomp(dictionary["shamt"])
            rt_value = Register_File[integer_nocomp(dictionary["rt"])]
            a = list_string(rt_value)
            print(f'{a} must be shifted right by {shift} amount')
            srl_val = ([0]*shift) + rt_value[:-shift]
            dictionary["RegWrVal"] = integer(srl_val)
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rd"])
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        def slt(dictionary):
            print("slt is executed")
            a = integer(Register_File[integer_nocomp(dictionary["rs"])])
            b = integer(Register_File[integer_nocomp(dictionary["rt"])])
            print(f'{a} and {b} are compared')
            if a<b:
                dictionary["RegWrVal"] = 1
            else:
                dictionary["RegWrVal"] = 0
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rd"])
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        if dictionary["funct"] == "100000":
            return add(dictionary)
        elif dictionary["funct"] == "100010":
            return sub(dictionary)
        elif dictionary["funct"] == "100100":
            return andl(dictionary)
        elif dictionary["funct"] == "100101":
            return orl(dictionary)
        elif dictionary["funct"] == "000000":
            return sll(dictionary)
        elif dictionary["funct"] == "000010":
            return srl(dictionary)
        elif dictionary["funct"] == "101010":
            return slt(dictionary)
    def exe_P(dictionary):
        def mul(dictionary):
            print("mul is execuuted")
            mulval = integer(Register_File[integer_nocomp(dictionary["rs"])]) * integer(Register_File[integer_nocomp(dictionary["rt"])])
            dictionary["RegWrVal"] = mulval
            dictionary["RegWrLoc"] = integer_nocomp(dictionary["rd"])
            d = ctrlset(dictionary,["MemAccess",False,"Writeback",True,"MemRd",False,"MemWr",False,"RegWr",True])
            return d
        if dictionary["funct"] == "000010":
            return mul(dictionary)
    def exe_NOP(dictionary):
        d=ctrlset(dictionary,["MemAccess",False,"Writeback",False,"MemRd",False,"MemWr",False,"RegWr",False])
        return d
    if D["type"] == "NOP":
        ans = exe_NOP(D)
    elif D["type"] == "Jtype":
        ans = exe_J(D)
    elif D["type"] == "Itype":
        ans = exe_I(D)
    elif D["type"] == "Rtype":
        ans = exe_R(D)
    elif D["type"] == "pseudo":
        ans = exe_P(D)
    print()
    return ans
def Memory_Access(D):
    global Data_Memory
    if D["MemAccess"]:
        print("MEMORY ACCESS STAGE")
        if D["MemWr"]:
            L = binary(D["MemWrVal"],32)
            print(D["MemWrVal"],"=",list_string(L),"must be written")
            print("Memory location to be written into is",addr[D["MemWrLoc"]])
            Data_Memory[addr[D["MemWrLoc"]]] = L[0:8]
            Data_Memory[addr[D["MemWrLoc"]+1]] = L[8:16]
            Data_Memory[addr[D["MemWrLoc"]+2]] = L[16:24]
            Data_Memory[addr[D["MemWrLoc"]+3]] = L[24:32]
            print("Data is written into memory")
        elif D["MemRd"]:
            L = Data_Memory[addr[D["MemRdLoc"]]] + Data_Memory[addr[D["MemRdLoc"]+1]]
            L = L + Data_Memory[addr[D["MemRdLoc"]+2]] + Data_Memory[addr[D["MemRdLoc"]+3]]
            print("Data read from memory is",list_string(L),"=",integer(L))
            D["RegWrVal"] = integer(L)
            print("Data is read from memory")
    else:
        print("THRE IS NO MEMORY ACCESS STAGE")
    print()
    return D
def Writeback(D):
    global Register_File
    if D["Writeback"] and D["RegWr"]:
        print("WRITEBACK TO REGISTER STAGE")
        print("Register location to be written is", D["RegWrLoc"])
        a = binary(D["RegWrVal"],32)
        print(list_string(a),"=",integer(a),"must be written")
        Register_File[D["RegWrLoc"]] = a
        print("data is written into register")
    else:
        print("THERE IS NO WRITEBACK STAGE")
    print()
    print("----------------------------------------------------------------------")
    print()
while PC<number_of_bytes:
    IF = Instruction_Fetch(PC)
    ID = Instruction_Decode(IF)
    EX = Instruction_Execute(ID)
    MEM = Memory_Access(EX)
    Writeback(MEM)
    PC = PC + 4
print("LCM =",integer(Register_File[2]))
print("HCF =",integer(Register_File[3]))
