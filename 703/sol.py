############### Linked List ###############

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.head = None
        self.length = 0

        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        new_node = Node(val)
        if self.head is None or val < self.head.data:
            new_node.next = self.head
            self.head = new_node
            
        else:
            temp = self.head
            while temp.next is not None and temp.next.data < val:
                temp = temp.next
            new_node.next = temp.next
            temp.next = new_node

        self.length += 1

        while self.length > self.k:
            self.head = self.head.next
            self.length -= 1

        return self.head.data

########### Min Heap ###############

class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []

        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            self._push(val)
        elif val > self.heap[0]:
            self.heap[0] = val
            self._heapify_down(0)

        return self.heap[0]

    def _push(self, val: int) -> None:
        self.heap.append(val)
        self._heapify_up(len(self.heap) - 1)

    def _heapify_up(self, i: int) -> None:
        while i > 0:
            parent = (i - 1) // 2
            if self.heap[i] < self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def _heapify_down(self, i: int) -> None:
        n = len(self.heap)

        while True:
            smallest = i
            left = 2 * i + 1
            right = 2 * i + 2

            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest == i:
                break

            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            i = smallest