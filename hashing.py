#Hashing:  prestoring the values into the Datastructure like list /Dictionary/set and then fetching it 

# Brute force Apporoach
n=[5,3,2,2,1,5,5,7,5,10]
m=[10,111,1,5,5,67,2]

# for num in m:
#     count = 0

#     for x in n:
#         if num == x:
#             count +=1


#     print(count)       

# Time complexity : O(n*m)=> O(n²)
#space complexity :O(1)

# bettter Approach
# Step  1 create a haslist
# hash_list =[0]*11

# #step 2 :Frequency array
# for num in n:
#     hash_list[num]+=1


# for num in m:
#     if num< 1 or num >10:
#         print(0)

#     else:
#         print(hash_list[num])    


# Time complexity : O(N)
# space complexity : O(1)
#         
#using Dictionary 


# num=[5,3,2,2,1,5,5,7,5,10]
# m=[10,111,1,5,5,67,2]  

 
# hash_map ={}

# n= len(num)

# for i in range(0,n):
#     hash_map[num[i]]=hash_map.get(num[i],0)+1


# for x in m:
#     print(hash_map.get(x,0))    

# print(hash_map)    


  # CHARACTER HASHING

n="azyxyyzaaaa"
q=["d","a","y","x"]

# hash_list =[0]*26

# for ch in n:
#     Asci_val=ord(ch)
#     index_value = Asci_val - 97
#     hash_list[index_value]+=1

# for ch in q:
#     Asci_val=ord(ch)
#     index_value = Asci_val-97
#     print(hash_list[index_value])    

# using Dictionary 

hash_map={}
#n1=len(n)

for ch in n:

    hash_map[ch]=hash_map.get(ch,0)+1


for ch in q:
    print(hash_map.get(ch,0))    

