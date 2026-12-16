
#A Frequency Map is a technique in DSA used to count how many times each element occurs in a list, string, or array.
# method 1

# nums=[1,3,4,5,1,1,4,5]

# freq_map = dict()

# for i in range(0,len(nums)):
#     if nums[i] in freq_map:
#         freq_map[nums[i]] +=1


#     else:
#         freq_map[nums[i]] = 1

# print(freq_map)            



# method 2 -> future use 

nums=[1,3,4,5,1,1,4,5]

hash_map ={}

n= len(nums)

for i in range(0,n):
    hash_map[nums[i]]=hash_map.get(nums[i],0)+1
    
    #.get() is a built-in dictionary method used to access the value of a key safely.

# syntax :dictionary.get(key, default_value)

print(hash_map)    


