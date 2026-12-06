class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        #greedy
        if len(intervals)==1:
            return 0
        intervals= sorted(intervals,key= lambda x:x[0])
        prevStart,prevEnd = None,None
        count = 0
        for [start,end] in intervals:
            if prevStart == None :
                prevStart,prevEnd = start,end
            elif start<prevEnd: 
                if prevEnd >=end:
                    prevStart,prevEnd = start,end
                print(start," ",end)
                count += 1
            else:
                prevStart=start
                prevEnd = end
                    

        return count