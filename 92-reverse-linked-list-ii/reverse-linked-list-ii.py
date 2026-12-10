# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if head is None or left==right:
            return head
        ltemp=head
        prev=None
        for i in range(left-1):
            prev=ltemp
            ltemp=ltemp.next
        rtemp=ltemp
        for j in range(right-left):
            rtemp=rtemp.next
        Nextnode=rtemp.next
        def reverseLL(left,stop):
            prev=None
            temp=left
            while temp!=stop:
                New=temp.next
                temp.next=prev
                prev=temp
                temp=New
            return prev
        Newhead=reverseLL(ltemp,Nextnode)
        if prev:
            prev.next=Newhead
        else:
            head=Newhead
        ltemp.next=Nextnode
        return head
            
        
        
