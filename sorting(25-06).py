# #bubble sort
# n = int(input("Enter size"))
# arr = []

# for i in range(n):
#     val = int(input("enter values"))
#     arr.append(val)

# for i in range(n):
#     for j in range(n - i - 1):
#         if arr[j] > arr[j + 1]:
#             arr[j], arr[j + 1] = arr[j + 1], arr[j]

# print("sorted array", arr)

# SELECTION SORT
# n = int(input("Enter the size: "))
# arr = []
# for i in range(n):
#     val = int(input("Enter value: "))
#     arr.append(val)
# for i in range(n):
#     min_index = i
#     for j in range(i+1, n):
#         if arr[j]<arr[min_index]:
#             min_index = j
#     arr[i], arr[min_index] = arr[min_index], arr[i]
# print("Sorted array ",arr)
    
#insertation
# n = int(input("Enter the size: "))
# arr = []
# for i in  range(n):
#     val = int(input("Enter the value: "))
#     arr.append(val)
# for i in range(1,n):
#     key = arr[1]
#     j = i-1
#     while j >=0 and arr[j] > key:
#         arr[j+1] = arr[j]
#         j -= 1
#         arr[j+1]=key
#         print(arr)

#26-06
#merge sort

# def mergesort(arr):
#     if len(arr)<=1:
#         return arr
#     mid = len(arr)//2
#     left = mergesort(arr[:mid])
#     right= mergesort(arr[mid:])
#     result = []
#     while left and right:
#         if left[0] < right[0]:
#             result.append(left.pop(0))
#         else:
#             result.append(right.pop(0))
#     result.extend(left)
#     result.extend(right)
#     return result
# arr= list(map(int, input("Enter the elements :").split()))
# sortedarray = mergesort(arr)
# print(sortedarray)

#flip sort
# def flip(arr,end):
#     start=0
#     while start<end:
#         arr[start], arr[end]=arr[end], arr[start]
#         start+=1
#         end-=1
# arr=list(map(int, input("enter elements").split()))
# for size in range(len(arr),1,-1):
#     maxindex=0
#     for i in range(1, size):
#         if arr[i]>arr[maxindex]:
#             maxindex=i
#     if maxindex!=size-1:
#         flip(arr, maxindex)
#         flip(arr, size-1)
# print(arr)


#counting sort
# arr = list(map(int, input("Enter nums: ").split()))
# max_num = max(arr)
# count=[0]*(max_num+1)
# for num in arr:
#     count[num]+=1
# for i in range(len(count)):
#     while count[i]>0:
#         print(i, end= ' ')
#         count[i] -= 1

#divide and conquer quick sort
# def flip(arr,end):
#     start=0
#     while start<end:
#         arr[start], arr[end]=arr[end], arr[start]
#         start+=1
#         end-=1
# arr=list(map(int, input("enter elements").split()))
# for size in range(len(arr),1,-1):
#     maxindex=0
#     for i in range(1, size):
#         if arr[i]>arr[maxindex]:
#             maxindex=i
#     if maxindex!=size-1:
#         flip(arr, maxindex)
#         flip(arr, size-1)
# print(arr)

#02-07
#double linked list

#insert at end
# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# head = None
# tail = None
# n = int(input("Enter number of nodes: "))
# for i in range(n):
#     data = int(input("Enter values: "))
#     newnode = node(data)
#     if head is None:
#         head = newnode
#         tail = newnode
#     else:
#         tail.next = newnode
#         newnode.prev = tail
#         tail = newnode
# temp = head
# while temp:
#     print(temp.data, end=' ')
#     temp = temp.next
# print("None")

#insert at beginning
# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# head = None
# n = int(input("Enter number of nodes: "))
# for i in range(n):
#     data = int(input("Enter values: "))
#     newnode = node(data)
#     if head is None:
#         head = newnode
#     else:
#         newnode.next = head
#         head.prev = newnode
#         head = newnode
# temp = head
# while temp: 
#     print(temp.data, end=' ')
#     temp = temp.next
# print("None")

#delete at end
# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# head = None
# tail = None
# n = int(input("Enter number of nodes: "))
# for i in range(n):
#     data = int(input("Enter values: "))
#     newnode = node(data)
#     if head is None:
#         head = newnode
#         tail = newnode
#     else:
#         tail.next = newnode
#         newnode.prev = tail
#         tail = newnode  
# print("Before deletion:")
# temp = head
# while temp:
#     print(temp.data, end=' ')
#     temp = temp.next
# print("None")
# #deletion at end


#03-07-2026
#insert at end
#circular linked list
# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# n = int(input("Enter number of nodes: "))
# head = None
# tail = None
# for i in range(n):
#     data = int(input("Enter node value: "))
#     newnode = node(data)
#     if head is None:
#         head = newnode
#         tail = newnode
#     else:
#         tail.next = newnode
#         tail = newnode
# tail.next = head# circular link
# temp = head
# while True:
#     print(temp.data, end='->')
#     temp = temp.next
#     if temp == head:
#         break
# print(head.data)

#insert at beginning


#insert at beginning at doubly circular linked list
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
n = int(input("Enter number of nodes: "))
head = None 
tail = None
for i in range(n):
    data = int(input("Enter node value: "))
    newnode = node(data)
    if head is None:
        head = newnode
        tail = newnode
        head.next = head
        head.prev = head
    else:
        newnode.next = head
        newnode.prev = tail
        tail.next = newnode
        head.prev = newnode
        head = newnode
temp = head
while True:
    print(temp.data, end='->')
    temp = temp.next
    if temp == head:
        break
print(head.data)
