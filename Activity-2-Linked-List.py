class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
head = None

def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    if head is None:
        head = newNode
    else:
        newNode.next = head
        head = newNode

def traverseLinkedList():
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")

def insertNodeAtEnd(data):
    global head
    newNode = Node(data)

    if head is None:
        head = newNode
        return

    current = head
    while current.next:
        current = current.next

    current.next = newNode

def insertNodeAfterGivenNode(target_data, data):
    current = head

    while current and current.data != target_data:
        current = current.next

    if current is None:
        print("The node does not exist")
        return

    newNode = Node(data)
    newNode.next = current.next
    current.next = newNode

insertNodeAtTheBeginning("tara")
insertNodeAtTheBeginning("gala gala")
insertNodeAtEnd("hello")

insertNodeAfterGivenNode("gala gala", "Everyone")

traverseLinkedList()
