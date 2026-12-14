a,b=map(int,input().split())
c1,c2=2,2
temp1,temp2=a,b
if temp1==0 or temp2==0:
    temp1=0
    temp2=0
else:
    while temp1!=temp2:
        if temp1<temp2:
            temp1=a*c1
            c1=c1+1
        else:
            temp2=b*c2
            c2=c2+1
print(temp1)
hcf=0
product = a*b
while temp1!=product:
    hcf=hcf+1
    temp1=temp2*hcf
print(hcf)
