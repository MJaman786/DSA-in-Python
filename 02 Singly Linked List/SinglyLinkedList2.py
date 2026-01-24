# Node class
class Node:
    def __init__(self, info, next=None):
        self.data = info
        self.next = next

# linked list class with methods
class SinglyLinkedList:
    def __init__(self, head=None):
        self.head = head

    # insert at start
    def insert_at_start(self, value):
        new_node = Node(value, None)

        if self.head is None:
            self.head = new_node
            return

        new_node.next = self.head
        self.head = new_node

    # insert at end
    def insert_at_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return
        
        current_node = self.head
        while current_node.next is not None:
            current_node = current_node.next
        
        current_node.next = new_node

    # insert in between
    def insert_at_kIndex(self, value, k):
        new_node = Node(value)

        # case 1: list is empty
        if self.head is None:
            self.head = new_node
            return
        
        # case 2: in between two nodes
        current_node = self.head
        for i in range(0, k-1):
            current_node = current_node.next

        new_node.next = current_node.next
        current_node.next = new_node

    # delete first node
    def delete_first_node(self):
        if self.head is None:
            print('List is empty')
            return
        
        self.head = self.head.next

    # delete last node
    def delete_last_node(self):
        if self.head.next is None:
            print('Only Last node is present')
            return

        current_node = self.head
        while current_node.next.next is not None:
            current_node = current_node.next
        
        current_node.next = None

    # delete node at kth index
    def delete_at_kTh_index(self, index):
        current_node = self.head

        if self.head is None:
            print('List is Empty')
            return

        if self.head.next is None:
            print(f'only node {self.head.data} is remaining..')
            return

        if index == 0:
            self.head = self.head.next
            return 

        for i in range(0, index-1):
            current_node = current_node.next

        current_node.next = current_node.next.next

    # update the data in Node
    def update_node_data_by_index(self, newValue, index):

        current_node = self.head
        for i in range(0, index):
            current_node = current_node.next
        
        current_node.data = newValue

    def update_node_data(self, old_Data, new_Data):
        current_node = self.head

        while current_node is not None:
            if (current_node.data == old_Data):
                current_node.data = new_Data
            current_node = current_node.next

    # printing linked list
    def PrintSinglyLinkedList(self):
        if self.head is None:
            print('List is Empty')
            return
        
        current_node = self.head
        while current_node is not None:
            print(current_node.data, end=" ")
            current_node = current_node.next

obj = SinglyLinkedList()
obj.insert_at_start(1)
obj.insert_at_end(2)
obj.insert_at_end(3)
obj.insert_at_kIndex(2.5, 2)
obj.insert_at_kIndex(4, 4)      # 1 2 2.5 3 4
obj.delete_first_node()         # 2 2.5 3 4
obj.delete_last_node()          # 2 2.5 3 
obj.delete_at_kTh_index(1)      # 2 3 
obj.delete_at_kTh_index(1)      # 2  
obj.delete_at_kTh_index(0)      # only node 2 is remaining..
obj.update_node_data_by_index(3, 0)      # 3
obj.update_node_data_by_index(6, 0)      # 6
obj.update_node_data_by_index(9, 0)      # 9
obj.update_node_data(9, 11)              # 11
obj.PrintSinglyLinkedList()