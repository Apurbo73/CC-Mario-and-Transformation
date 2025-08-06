import math
n = int (input())
for _ in range (n):
    a= int(input())
    b = a%3
    if(b==0):
        print ("Normal")
    if b==1:
        print( "Huge")
    if(b==2):
        print("Small")
        