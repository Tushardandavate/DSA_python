# to find the factors of numbers

# Brute force Approach 

# num = 20
# result = []

# for i in range(1,num+1):
#     if num % i==0:


#         result.append(i)

# print(result)       # use print while you running script directly 

 # Time complexity : o (n)
# Space complexity : O(k)  k would be the total no of factors

# better Approach

# num = 30

# result = []

# def factor_of_numb(num):
    

#     result = []

#     for i in range(1,num//2 +1):
#         if num % i == 0:
#             result.append(i)

#     result.append(num)

#     return result               
                
                
# print(factor_of_numb(30))               
       
 # Time complexity : o (n/2) => o(n)*1/2 => o(n)
# Space complexity : O(k) 



# better Approach 
import math 
def factor_of_numbers(num):
    result =[]
    for i in range(1,int(math.sqrt(num))+1):
        if num % i == 0:
            result.append(i)
            if num//i != i:
                result.append(num//i)       

    result.sort()
    return result


print(factor_of_numbers(36))            
        

