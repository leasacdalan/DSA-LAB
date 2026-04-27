class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
head = None
 
def insertNodeAtTheBeginning(data):
    global head 
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        newNode.next = head 
        head = newNode
    
def traverseLinkedList():
     current = head
     while(current):
         print(current.data, end=" -> ")
         current = current.next
         
def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head 
        while(current.next !=None):
            current = current.next
        current.next = newNode
        
def insertNodeAfterGivenNode(data, node):
    global head
    newNode = Node(data)
    
    if(head == None):
        head =newNode
    else:
        current = head.next
        prev = head
        while(prev.data != node):
           prev = current 
           current = current.next
           
           if(prev == None):
               print('The node does not exist')
               return

    newNode.next = current
    prev.next = newNode
  
 
insertNodeAtTheBeginning('Anyone by Justine Bieber')
insertNodeAtTheBeginning('You Be in my heart by NIKI')
insertNodeAtTheBeginning('Tahanan by El Manu')

insertNodeAtTheEnd('Dito Sakin by Earl Agustine')
insertNodeAtTheEnd('Magbalik by Callalily')

insertNodeAfterGivenNode('Multo by Cup Joe', 'Dito Sakin by Earl Agustine')
insertNodeAfterGivenNode('Kalapastangan by Fitterkarma', 'Multo by Cup Joe')
  
traverseLinkedList()
  