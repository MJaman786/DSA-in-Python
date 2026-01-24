class Node:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class SinglyLinkedList:
    def __init__(self, head=None):
        self.head = head

    # Insert a node at the end of the linked list
    def insert_at_end(self, value):
        new_node = Node(value) # node is created with (value, None)

        # Case 1: List is empty
        if self.head is None:
            self.head = new_node # head = new_node
            return

        # Case 2: Traverse to the last node
        current_node = self.head
        while current_node.next is not None:    
            current_node = current_node.next

        # Attach new node at the end
        current_node.next = new_node
        
    # Insert Node at ' START '
    def insert_at_start(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return
        
        # current_node = self.head
        new_node.next = self.head
        self.head = new_node

    # Inserting at kTH index
    def insert_at_kTH_index(self, k, value):
        new_node = Node(value)

        current_node = self.head
        for i in range(0, k-1):
            current_node = current_node.next
            
        new_node.next = current_node.next
        current_node.next = new_node

    # Print all elements of the linked list
    def print_linked_list(self):
        print('Elements: ',end="")
        current_node = self.head
        while current_node is not None:
            print(current_node.data,end=" ")
            current_node = current_node.next


# Driver code
linked_list = SinglyLinkedList()
linked_list.insert_at_end(10)
linked_list.insert_at_end(20)
linked_list.insert_at_end(30)
linked_list.insert_at_end(30)
linked_list.insert_at_start(2)

linked_list.print_linked_list()
