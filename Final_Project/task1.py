from __future__ import annotations
from typing import Optional, Tuple, List

# Вузол однозв'язного списку
class ListNode:
    def __init__(self, val: int, next: Optional['ListNode'] = None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"{self.val}"

# Однозв'язний список
class SinglyLinkedList:
    def __init__(self, values: Optional[List[int]] = None):
        self.head: Optional[ListNode] = None
        if values:
            for v in reversed(values):
                self.head = ListNode(v, self.head)

    # Перетворення у звичайний список
    def to_list(self) -> List[int]:
        res = []
        cur = self.head
        while cur:
            res.append(cur.val)
            cur = cur.next
        return res

    # Реверс списку на місці
    def reverse(self):
        prev = None
        cur = self.head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev

    # Сортування списку через Merge Sort
    def sort(self):
        # Розділ списку на дві половини
        def split(head: Optional[ListNode]) -> Tuple[Optional[ListNode], Optional[ListNode]]:
            if not head or not head.next:
                return head, None
            slow, fast = head, head.next
            while fast and fast.next:
                slow = slow.next
                fast = fast.next.next
            mid = slow.next
            slow.next = None
            return head, mid

        # Злиття двох відсортованих списків
        def merge(a: Optional[ListNode], b: Optional[ListNode]) -> Optional[ListNode]:
            dummy = ListNode(0)
            tail = dummy
            while a and b:
                if a.val <= b.val:
                    tail.next = a
                    a = a.next
                else:
                    tail.next = b
                    b = b.next
                tail = tail.next
            tail.next = a or b
            return dummy.next

        # Merge Sort
        def mergesort(node: Optional[ListNode]) -> Optional[ListNode]:
            if not node or not node.next:
                return node
            left, right = split(node)
            return merge(mergesort(left), mergesort(right))

        self.head = mergesort(self.head)

    # Злиття двох відсортованих списків -> статичний метод
    @staticmethod
    def merge_sorted(a: Optional[ListNode], b: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy
        while a and b:
            if a.val <= b.val:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next
        tail.next = a or b
        return dummy.next

# Демонстрація роботи
if __name__ == "__main__":
    
    lst = SinglyLinkedList([3, 1, 4, 1, 5, 9, 2])
    print("Оригінал:", lst.to_list())
    lst.reverse()
    print("Реверс:", lst.to_list())

    lst2 = SinglyLinkedList([7, 3, 2, 8, 6, 5])
    print("Несортований:", lst2.to_list())
    lst2.sort()
    print("Відсортований:", lst2.to_list())

    a = SinglyLinkedList([1, 3, 5])
    b = SinglyLinkedList([2, 4, 6])
    merged_head = SinglyLinkedList.merge_sorted(a.head, b.head)

    # Вивід злитого списку
    tmp = merged_head
    out = []
    while tmp:
        out.append(tmp.val)
        tmp = tmp.next
    print("Злиття двох відсортованих списків:", out)