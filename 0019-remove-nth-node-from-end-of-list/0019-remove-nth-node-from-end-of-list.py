class Solution:
    def removeNthFromEnd(self,head,n):
        dummy=ListNode(0)
        dummy.next=head
        slow=dummy
        fast=dummy #d->1->2->3->4-5
    #n=2 that is we need to delete 4 ie 2nd from last

        for i in range(n+1): #d(s)->1->2->3(f)->4->5
            fast=fast.next
        while fast:
            slow=slow.next 
            fast=fast.next
        #d(s)->1->2->3(slow)->4->5(f=none)
        slow.next=slow.next.next #3->5
        return dummy.next

