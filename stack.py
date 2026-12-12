# Stack sederhana (LIFO) yang dibuat menggunakan linked list.
# Dipakai untuk penelusuran tree secara DFS (pasangan dari queue untuk BFS).
class StackNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class ManualStack:
    def __init__(self):
        self.top = None
        self.size = 0

    def is_empty(self):
        return self.top is None

    def push(self, data):
        node_baru = StackNode(data)
        node_baru.next = self.top
        self.top = node_baru
        self.size += 1

    def pop(self):
        if self.is_empty():
            return None

        data = self.top.data
        self.top = self.top.next
        self.size -= 1
        return data
