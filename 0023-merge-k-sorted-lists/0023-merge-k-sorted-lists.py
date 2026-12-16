class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        values = []

        for node in lists:
            while node:
                values.append(node.val)
                node = node.next

        values.sort()

        dummy = ListNode(0)
        current = dummy

        for value in values:
            current.next = ListNode(value)
            current = current.next

        return dummy.next