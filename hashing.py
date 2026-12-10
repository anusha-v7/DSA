#hashing: it is used to store or retrive data using unique key instead of searching through entire array

# arr=[1,2,3,4,5,1,3,2]
# freq={}
# for num in arr:
#     if num in freq:
#         freq[num] +=1
#     freq[num]=1
# print(freq)

class hashtable:
    def __init__(self):
        self.size=10
        self.table=[None] * self.size

    def hashfunction(self,key):
        return key % self.size

    def insert(self,key,value):
        index=self.hashfunction(key)
        self.table[index]=(key,value)

    def search(self,key):
        index = self.hashfunction(key)

        if self.table[index] is not None:
            if self.table[index][0]==key:
                return self.table[index][1]

        return "not found"

ht=hashtable()

ht.insert(101,"anusha")
ht.insert(102,"chinnu")

print(ht.search(101))