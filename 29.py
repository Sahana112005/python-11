#check for a perfect number
"""
x=int(input())                               #6
sum=0
for i in range(1,x):                         #1 2 3 4 5 
    if x%i==0:
        sum=sum+i
if x==sum:
    print("perfect number")                  #perfect 
else:
    print("not a perfrct number")
"""
#fibonacci series
"""
n=5
f=0
s=1
for i in range(n):
    print(f,end=" ")                          #0 1 1 2 3 
    f,s=s,f+s
"""
#count even and odd digits in a 6digit numbers
"""
n=int(input())                              #345672
even_count=0
odd_count=0
for i in str(n):
    if int(i)%2==0:
        even_count=even_count+1
    else:
        odd_count=odd_count+1
print(even_count)                           #3
print(odd_count)                            #3
"""
#while loop
"""
n=int(input())                              #345672
even_count=0  
odd_count=0
while n!=0:    #if we want to give -ve values (n>0)
    d=n%10         
    if d%2==0:
        even_count=even_count+1
    else:
        odd_count=odd_count+1
    n=n//10
print(even_count)                          #3
print(odd_count)                           #3
"""
#place value of digit
"""
n = int(input("Enter the number: "))
d = int(input("Enter the digit to find: "))
num_str = str(n)
digit_str = str(d)
reversed_num = num_str[::-1]
if digit_str not in num_str:
    print("Digit not found in the number")
elif reversed_num[0] == digit_str:
    print("ones place")                        
elif reversed_num[1] == digit_str:
    print("tens place")
elif reversed_num[2] == digit_str:
    print("hundreds place")
else:
    print("Higher place value")
"""
#nested loops(*) patterns
"""
for i in range(4):
    for j in range(4):
         print("*",end=" ")
    print()     
"""
"""
for i in range(4):
    for j in range(i+1):
        print("*",end=" ")
    print()
"""
"""
for i in range(5):                 # 0     1       2         3        4
    for j in range(5-i):           #5-0=5 , 5-1=4 , 5-2=3 , 5-3=2 ,  5-4=1
        print("*",end=" ")
    print()                

"""

































       
    
