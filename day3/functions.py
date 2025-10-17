'''def add(num1,num2):
    total=num1+num2
    return total   
x=add(2,4)
print(x)
y=add (5,6)
print(y*2)
add(12,10)'''


def calc_total(L):
    total=0
    for i in L:
        total+=i
    return total
print(calc_total([2,1,3,4,5]))



def search_L(L,target):
    if target in L:
        print("Yes target found")
    else:
        print("not found")
search_L([3,2,4,5,6],3)        
        
   

    
