
class Solution:
    def middleNode(self, head):

        slow = head
        fast = head

        while fast and fast.next:

            # Slow moves 1 step
            slow = slow.next

            # Fast moves 2 steps
            fast = fast.next.next

        return slow
