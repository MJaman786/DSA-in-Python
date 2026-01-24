class Node:
    def __init__(self, info):
        self.prev = None
        self.data = info
        self.next = None
    
class dubblyLinkedList:
    def __init__(self):
        self.head = None

    # insert node at START
    def insert_at_start(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return 
        
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    # insert node at END
    def insert_at_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
        
        current_node = self.head
        while current_node.next is not None:
            current_node = current_node.next

        new_node.prev = current_node
        current_node.next = new_node

    # length of list 
    def length_of_list(self):
        sizeOfList = 0

        current_node = self.head
        while current_node is not None:
            sizeOfList = sizeOfList + 1
            current_node = current_node.next
        
        return sizeOfList


    # insert node at between or any index
    def insert_at_index(self, value, index):
        new_node = Node(value)
  
        # case 0: when index is 0
        if index == 0:
            print("You can't insert at 0th index")
            return
        
        # case 1: index is equal or greater than linkedlist
        lengthOfLinkedList = self.length_of_list()
        if index >= lengthOfLinkedList - 1:
            current_node = self.head
            while current_node.next is not None:
                current_node = current_node.next
                new_node.prev = current_node
            current_node.next = new_node
            return

        # case 2: insert in between of two nodes
        current_node = self.head
        for i in range(index-1):
            current_node = current_node.next

        new_node.prev = current_node
        new_node.next = current_node.next
        current_node.next = new_node
        current_node.next.prev = new_node

    def print_linked_list(self):
        
        if self.head is None:
            print('List is Empty :( ')

        current_node = self.head
        while current_node is not None:
            print(current_node.data, end=' ')
            current_node = current_node.next

obj = dubblyLinkedList()
obj.insert_at_start(2)           # 2
obj.insert_at_start(1)           # 1 2
obj.insert_at_end(3)             # 1 2 3
obj.insert_at_end(4)             # 1 2 3 4 
obj.insert_at_index(1, 0)        # You can't insert at 0th index
obj.insert_at_index(3, 1)        # 1 3 2 3 4
obj.insert_at_index(8, 4)        # 1 3 2 3 4 8    -> insert when index == length of list
obj.insert_at_index(9, 10)       # 1 3 2 3 4 8 9  -> as 10th index is greater than size of list 
print(f'Length of Linked List: {obj.length_of_list()}') # Length of Linked List: 7
obj.print_linked_list()     
