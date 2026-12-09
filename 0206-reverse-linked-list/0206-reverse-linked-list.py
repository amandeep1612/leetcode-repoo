class Solution:
    def reverseList(self, head):
        prev=None
        current=head
        while current:
            nextNode=current.next
            current.next=prev
            prev=current
            current=nextNode
        return prev

        #brute force
    
        '''if head is None:
            return None
        stack=[]
        current=head
        while current:
            stack.append(current)
            current=current.next

        newhead=stack.pop()
        current=newhead
        while stack:
            current.next=stack.pop()
            current=current.next
        current.next=None
        return newhead'''



        
        