# To count the number of Digits in Integer


def count_digits(n):
    # if n==0:
    #     return 1

    n=abs(n)

    #The abs() function returns the absolute value of the specified number.

    count = 0 # initilize
# Reomove one digit at a time
    while n > 0:
        count +=1
        
        n= n // 10
    return count 

if __name__ == "__main__":
    n=int(input("Enter the integer to count digits:-"))


print(count_digits(n))    
    


# Time complexity : o (logn)
# Space complexity : O(1)
