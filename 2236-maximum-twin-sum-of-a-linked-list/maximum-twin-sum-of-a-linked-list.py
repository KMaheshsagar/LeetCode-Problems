# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
       slow=head
       fast=head
       prev=None
       while fast and fast.next:
        prev=slow
        slow=slow.next
        fast=fast.next.next
       def reverseLL(head):
        temp=head
        prev=None
        while temp:
            new=temp.next
            temp.next=prev
            prev=temp
            temp=new
        return prev
       prev.next=reverseLL(slow)
       temp=head
       maxsum=0
       while temp!=prev.next and prev.next:
            maxsum=max(maxsum,temp.val+prev.next.val)
            temp=temp.next
            prev.next=prev.next.next
       return maxsum
