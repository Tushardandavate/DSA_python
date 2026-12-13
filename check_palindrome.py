def check_palindrome(num):
    n=num

    result = 0

    while n > 0:
        last_digit=n%10
        result = (result *10)+ last_digit

        n = n//10

    return num == result   



if __name__ == "__main__":
    num=int(input("Enter the integer to check palindrome:-"))


print(check_palindrome(num))    



# Time complexity : o (logn)
# Space complexity : O(1) const space