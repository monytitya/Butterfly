#HM1  
def factorial(n):  #factorial name of function (n​ = the value  តម្លៃដែលយើងបញ្ចូល)
    result = 1     # create a variable to store the result
    for i in range(1, n + 1):  # loop from 1 to n
        result *= i  # result =  result * i
    return result  

n = int(input("If N = "))
print(1,"*",n,"Factorial =", factorial(n))  
#Note if n = 4 (1*2*3*4 = 24)    
