# Antrian sederhana yang dibuat menggunakan linked list.
class QueueNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class ManualQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        node_baru = QueueNode(data)

        if self.rear is None:
            self.front = node_baru
            self.rear = node_baru
        else:
            self.rear.next = node_baru
            self.rear = node_baru

        self.size += 1

    def dequeue(self):
        if self.is_empty():
            return None

        data = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        self.size -= 1
        return data
