# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None:
            return head
        count=0
        temp=head
        while temp:
            count+=1
            temp=temp.next
        k=k%count
        if k==0:
            return head
        dummy=ListNode(next=head)
        slow=dummy
        fast=dummy
        for _ in range(k):
            fast=fast.next
        while fast and fast.next:
            slow=slow.next
            fast=fast.next
        new_head=slow.next
        slow.next=None
        fast.next=head
        head=new_head
        
        return head
        