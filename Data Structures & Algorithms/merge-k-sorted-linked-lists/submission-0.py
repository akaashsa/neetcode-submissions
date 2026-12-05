# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        
        min_heap = []
        for i in range(len(lists)):
            if lists[i]:
                heapq.heappush(min_heap,(lists[i].val,i,lists[i]))
            
            else :
                continue
            
        ans = ListNode(None)
        head =  ListNode(None)

        if not min_heap:
            return None
        while min_heap:
            _,i,curr_node = heapq.heappop(min_heap)
            if head.val==None:
                head = curr_node
                ans = head
            else:
                head.next= curr_node
                head = head.next
            
            if curr_node.next :
                curr_node = curr_node.next
                heapq.heappush(min_heap,(curr_node.val,i,curr_node))

        return ans