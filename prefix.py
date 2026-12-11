class prefix:
    def __init__(self,arr):
        self.arr=arr
        self.prefix=[0]*len(self.arr)
        self.prefix[0]=self.arr[0]

    def sum(self):
         

        for i in range(1,len(self.arr)):
            self.prefix[0] = self.arr[0]
            self.prefix[i]=self.prefix[i-1]+self.arr[i]
        print(self.prefix)

    def calc(self,left,right):
        self.left=left
        self.right=right

        if left==0:
            answer=self.prefix[right]
        else:
            answer=self.prefix[right]-self.prefix[left-1]
        print(f"the answer is {answer}")
     
 

p=prefix([1,2,3,4,5,6])
p.sum()
p.calc(1,3)