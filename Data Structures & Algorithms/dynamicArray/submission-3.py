class DynamicArray:
    
    def __init__(self, capacity: int):

        self.capacity = capacity
        self.array = [0]*capacity
        self.last = 0

    def get(self, i: int) -> int:
        if i<=self.last:
            return self.array[i]

    def set(self, i: int, n: int) -> None:
        if i<=self.last and self.array[i]!=0:

            self.array[i] = n


    def pushback(self, n: int) -> None:
        if self.last==self.capacity:
            self.resize()
        self.array[self.last]=n
        self.last +=1

    def popback(self) -> int:
        if self.array:
            ans = self.array[self.last-1]
            self.last -=1 
            return ans

 

    def resize(self) -> None:
        self.capacity += self.capacity
        nu_array = [0]*self.capacity
        for i in range(self.last):
            nu_array[i] = self.array[i]
        self.array = nu_array


    def getSize(self) -> int:
        return self.last
        
    
    def getCapacity(self) -> int:
        return self.capacity
