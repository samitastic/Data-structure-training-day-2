#program 1
# mylist = ["prashnat", "Anshish", "komal", "ankush", "Ashish", 77, "sandip", 60,52,"Samita"]
# print(mylist)
# print(type(mylist))
# print(mylist[0])
# print(mylist[1])
# print(mylist[2])
# print(mylist[-1])
# print(mylist[2:5])
# print(mylist[:5])
# print(mylist[1:])
# print(mylist[1:8:2])
# print(mylist[:])
# print(mylist[::-1])


#program 2
# mylist = ["prashnat", "Anshish", "komal", "ankush", "Ashish", 77, "sandip", 60,52,"devyani"]
# print(mylist)
# mylist[2]= "Akshy"
# print(mylist)

#program 3
# if "ankush" in mylist:
#     print("yes ankush is avilable")
# else:
#     print('not available')    

#to addd an item at specific position
# mylist.insert(1,"sanket")
# print(mylist)

# mylist.remove("sandip")
# print(mylist)

# mylist.append('harsh')
# mylist.append("laxman")
# print(mylist)

# if "ankush" in mylist:
#     print("yes ankush is avilable")
# else:
#     print('not available') 


#program 4
# mylist = [['prashant', 'jha'],['85.56'],[440022,"yyy"]]
# print("example of multidimentional list: ")
# print(mylist)
# #print(mylist[row][col])
# print(mylist[0][0]) #'prashant'
# print(mylist[0][1]) #'jha'
# print(mylist[1][0]) #85.56
# print(mylist[2][0]) #440022
# print(mylist[2][1]) #"yyy"

#program 5
# list1 = ["prashant", "jha"]
# print(list1*2) #it will print two timwa

#program 6
# list2 = [50,25,50]
# print(list1+list2)

#program 7
# list2 = [50,25,50,'prashant']
# del list2[2]
# #del list 2
# print(list2)

#program 8
# list2 = [50,25,50,'prashant']
# list2.clear()
# print(list2)

#program 9
# name = "prashant" #str
# print(name)
# myname = list(name) #typecasting
# print(myname)
# #we have use list constructor

#program 10
# mylist = [40,30,20,10]
# mylist.reverse()
# print(mylist)

#program 11
#sortingb exmaple
# mylist = [44,22,77,0,9,88] #0,9,22,44,77,88
# mylist.sort() #reverse=True
# print(mylist)

#program 12
# mylist = [44,22,77,0,9,88]
# newlist = mylist #assigning the address
# print(id(mylist))
# print(id(newlist))
# mylist[0]="prashant"
# print(mylist)
# print(newlist)

#program 13
# arr = [[1,2,3,4],
#        [4,5,6,7],
#        [8,9,10,11],
#        [12,13,14,15]]
# for i in range(0,4):#i=3
#     print(arr[i].pop())


#program 14
# arr = [1,2,3,4,5,6]
# for i in range(1,6):
#     arr[i -1] = arr[i]
# for i in range(0, 6):
#     print(arr[i], end = "")


#program 15
# fruit_list1 = ['Apple', 'Berry', 'Cherry', 'Papaya']
# fruit_list2 = fruit_list1
# fruit_list3 = fruit_list1[:]
# fruit_list2[0] = 'Guava'
# fruit_list3[1] = 'Kiwi'


#program 16
# sum = 0
# for ls in (fruit_list1, fruit_list2, fruit_list3):
#     if ls[0] == 'Guava':
#         sum += 1
#     if ls[1] == 'Kiwi':
#         sum += 20

# print(sum)


#program 17
# a = [1,2,3,4,5,6,7,8,9]
# a[::2]=10,20,30,40,50,60
# print(a)

#program 18
# a=[1,2,3,4,5]
# print(a[3:0:-1])


#program 1
#Tuple

# mytuple = ("prashant", "Ashish", "Rahul", "Sandip", "Komal", "ankush", "Rajesj", 23,3,15,77,"sandip")
# print(mytuple)
# print(type(mytuple))

# mytuple[2] = "sunil"
# print(mytuple)


#program 2
# init_tuple = ()
# print(init_tuple._len_())
      
#program 3
# init_tuple_a = 'a', 'b'
# init_tuple_b = ('a', 'b')
# print (init_tuple_a == init_tuple_b)

#program 4
# init_tuple_a = '1', '2'
# init_tuple_b = ('3', '4')
# print (init_tuple_a + init_tuple_b)

#program 5
# init_tuple = ('python',) * 3
# print(type(init_tuple))

#program 6
# init_tuple = (1,) *3
# init_tuple[0] = 2
# print(init_tuple)

#
# init_tuple = ((1,2),) * 7
# print(len(init_tuple[3:8]))

#program 7
# names=[4,2,5,6,8,2]
# for i in names:#i=6:2
#     print(i)

#program 8
# A = [4,0,2,5,0,1] #i/p
# for i in A:#i=4:0
#     if i == 0:
#         A.remove(i)
#         A.append(i)
# print(A)        

#program 9
# A = [1,2,2,3,4,4,5]
# newlist =[] #[1,2,3]
# for i in A: #i=3:3
#     if i not in newlist:
#         newlist.append(i)
# print(newlist)        


#program 10
#sample input: [1,2,3], [2,3,4], [3,4,5]
# A = [1,2,3]
# B = [2,3,4]
# C = [3,4,5]
# for i in A: #i=2:3
#     if i in B and i in C:
#         print(i)


#program 11
#WAP to calculate and return the sum of the distances between the adjacent numbers in an array of positive integers
# n = int(input("Enter size of array"))
# arr = []
# for i in range(n):
#     val = int(input("Enter the value of array:"))
#     arr.append(val)
# sum =0#12    
# print(arr) #[10,11,7,12,14]
# for i in range(n): #i=0
#     if i+1 in arr:
#         sum=abs(arr[i]-arr[i+1]) #12-14 =2
       
# print(sum)


#program 12
# for i in range(1,5):
#     if i ==3:#3
#         continue
#     print(i)


#program 13
# for i,j in zip(range(1,6), range(5,0,-1)): #i=5, j=1
#     if i ==3 and j == 3:
#         continue
#     print(i," ",j)



#program 14
#WAP to move *
# name = 'prashant*is*a*good*programmer'
# newname=''
# val = ''#*
# for i in name: #1=0:p
#     if i !='*':
#         newname +=i
#     else:
#         val+=i
# print(newname)
# print(str(val+newname))        



#program 15
#BODMAS
# a = 50
# b = 30
# c = 20
# d = 10
# print((a+b)*c/d) #160
# print((a-b)*(c/d)) #40
# print(a+(b*c)/d) #110


#program 16
# x = ['A', 'B', 'C']
# y = ['A', 'B', 'C']
# z = [1,2,3,4]
# print(x==y)
# print(x==z)
# print(x != z)


#program 17
#WAP to check if the two string are anagram of each other
# str1 = "listen"
# str2 = "silent"

# if sorted(str1) == sorted(str2):
#   print("Anagram")
# else:
#   print("Not anagram") 


#program 18
# str1 = "This is aa sentences"
# count = 1
# for i in str1:
#    if i == ' ':
#         count+=1
# print(count)        





