
from typing import Optional


class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None


    def __str__(self):
        values = []
        cur = self.head

        while cur:
            values.append(str(cur.data))
            cur = cur.next

        return " -> ".join(values) + " -> None"
    

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node 
 

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return
        
        cur = self.head
        while cur.next:
            cur = cur.next

        cur.next = new_node


    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Попереднього вузла не існує.")
            return
        
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node


    def delete_node(self, key: int):
        cur = self.head

        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return
        
        prev = None

        while cur and cur.data != key:
            prev = cur
            cur = cur.next
        if cur is None:
            return
        
        prev.next = cur.next
        cur = None

    def search_element(self, data: int) -> Optional[Node]:
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None  
    

    # 1. Реверс зв’язного списку
    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next   
            current.next = prev        
            prev = current             
            current = next_node        

        self.head = prev  


    # 2. Cортування зв’язного списку за допомогою алгоритму Merge Sort
    # Пошук середини списку
    def get_middle(self, head):
        if head is None:
            return head

        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        return slow
    

    # Злиття двох відсортованих списків
    def sorted_merge(self, left, right):

        if left is None:
            return right

        if right is None:
            return left

        if left.data <= right.data:
            result = left
            result.next = self.sorted_merge(left.next, right)
        else:
            result = right
            result.next = self.sorted_merge(left, right.next)

        return result
    

    # Merge Sort
    def merge_sort(self, head):

        if head is None or head.next is None:
            return head

        middle = self.get_middle(head)
        next_to_middle = middle.next

        middle.next = None

        left = self.merge_sort(head)
        right = self.merge_sort(next_to_middle)

        sorted_list = self.sorted_merge(left, right)

        return sorted_list
    

    def sort(self):
        self.head = self.merge_sort(self.head)
    

    def print_list(self):
        current = self.head

        while current:
            print(current.data)
            current = current.next    


# Тестування реверсу зв’язного списку
llist1 = LinkedList() 
 
llist1.insert_at_beginning(5)
llist1.insert_at_beginning(10)
llist1.insert_at_beginning(25)  
llist1.insert_at_end(20)
llist1.insert_at_end(15) 
 
print("Зв'язний список:")
llist1.print_list()

llist1.reverse()

print("Зв'язний список після реверсу:")
llist1.print_list()

# Тестування сортування зв’язного списку
llist1.sort()

print("Після сортування:")
llist1.print_list()


# 3. Об’єднання двох відсортованих списків в один відсортований список 
def merge_two_sorted_lists(list1, list2): 
    result = Node()
    tail = result

    while list1 and list2: 
        if list1.data <= list2.data:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next

        tail = tail.next

    # додаємо залишок
    if list1:
        tail.next = list1

    if list2:
        tail.next = list2

    return result.next     
        

# Тестування об’єднання двох відсортованих списків
llist2 = LinkedList()   
llist2.insert_at_end(18)
llist2.insert_at_end(24)
llist2.insert_at_end(26)

merged = LinkedList()
merged.head = merge_two_sorted_lists(llist1.head, llist2.head)

print("Об'єднаний список:")
merged.print_list()



 