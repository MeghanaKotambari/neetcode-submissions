
from math import gcd

class Solution:
    def insertGreatestCommonDivisors(self, head):
        curr = head

        while curr and curr.next:
            gcd_val = gcd(curr.val, curr.next.val)

            new_node = ListNode(gcd_val)

            new_node.next = curr.next
            curr.next = new_node

            curr = new_node.next

        return head
