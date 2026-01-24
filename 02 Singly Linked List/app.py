class Node: 
    def __init__(self, info, next=None):
        self.data = info
        self.next = next
    
a = Node(10)
print(a) # <__main__.Node object at 0x000001C5FFD286E0>
print(a.data) # 10
print(a.next) # None

b = Node(20)
print(b) # <__main__.Node object at 0x000001F7F0EEC550>
print(b.data) # 20
print(b.next) # None

c = Node(30)
print(c) # <__main__.Node object at 0x000001F7F0EEC550>
print(c.data) # 20
print(c.next) # None

a.next = b # storing address of b in a.next 
print(a.next) # <__main__.Node object at 0x000001D36D90C550>
print(a.next.data) # 20

b.next = c # storing address of b in a.next 
print(b.next) # <__main__.Node object at 0x000001D36D90C550>
print(b.next.data) # 20

head = a # head stores address of a
print(head) # <__main__.Node object at 0x00000211EEA986E0>
print(head.data) # 10
print(head.next.data) # 20
print(head.next.next.data) # 30

# now the linked list is made 
# head -> a (10, address(b)) -> b (20, None)

