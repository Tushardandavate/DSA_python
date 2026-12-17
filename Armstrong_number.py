# To_check_Armst_no = int(input("Enter the number : - "))

# num = To_check_Armst_no

# num_str = str(num)
# num_digit = len(num_str)

# sum_of_digit = 0

# while num > 0:
#     digit = num % 10
#     sum_of_digit = sum_of_digit + digit ** num_digit
#     num = num // 10

# if sum_of_digit ==  To_check_Armst_no:
#     print("Armstrong number")

# else:
#     print("not a Armstrong no")      






def armstrongno(num):

    n = num
    num_str = str(n)
    num_digit = len(num_str)
    sum = 0


    while n > 0:
        digit = n % 10
        sum = sum + digit ** num_digit
        n= n//10

    if num == sum:
          print("Armstrong no")

    else:
         print("not a Armstrong no") 

   

        
if __name__ == "__main__":
        num =int(input("Enter a no to check armstrong no:-"))         


armstrongno(num)



# Time complexity : o (logn)
# Space complexity : O(1)





# n=123
def armstrong_number(n):
     n = num 
     num_str = str(num)
     digits = len(num)

     sum = 0 

     while num > 0:
          last_digits = num % 10 
          sum = sum + last_digit ** digits
          num = num // 10


    
     if n == sum:
         print("Armstrong number")

     else:
         print("Not A Armstrong")     
      




print(armstrong_number(12354))     
     