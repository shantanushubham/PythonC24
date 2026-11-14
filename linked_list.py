class ListNode:

    def __init__(self, value, next=None):
        self.value = value
        self.next = next

    def __str__(self):
        return f"{self.value}"

    def print_list(self):
        print_line = ""
        current = self
        while current is not None:
            print_line += f"{current.value} -> "
            current = current.next
        print_line += "None"
        print(print_line)

# 10 -> 20 -> 30
head_node = ListNode(10, ListNode(20, ListNode(30)))
head_node.print_list()

########################################################

class DListNode:

    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next

    def __str__(self):
        return f"{self.value}"

    def print_list(self):
        print_line = ""
        current = self
        while current is not None:
            print_line += f"{current.value} -> "
            current = current.next
        print_line += "None"
        print(print_line)

# 10 <-> 20 <-> 30
head_node = DListNode(10)
second_node = DListNode(20, head_node, None)
head_node.next = second_node
third_node = DListNode(30, second_node, None)
second_node.next = third_node

head_node.print_list()