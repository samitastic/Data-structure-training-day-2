#program 1
# name = "Prashantjha"
# #indexing= 012345678910
# print(name[0]) #p
# print(name[1]) #r
# print(name[-1]) #a
# #print(name[15])Error string index out of range
# print(name[0:5]) #end-1, 5-1= 4 prash
# print(name[1:]) #rashantjha
# print(name[:5]) #5-1 =4 prash
# print(name[:]) #prashantjha
# print(name[1:8:2]) #'''8-1=7= rsat
# print(name[::-1])


#program 2
# s = "Python is a High level programming Language"
# print(s.lower())
# print(s.upper())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())


#program 3
# print('Subjects Marks :')
# phy = 50
# chem = 60
# math = 70
# print("physics ={} chemistry ={} math={} ". format(phy,chem,math))
# print("physics ={0} chemistry ={1} math ={2} ". format(phy,chem,math))
# print("physics ={x} chemistry={y} math{z} ".format(x=phy, y=chem, z=math))
# total = phy+chem+math
# print("Total Marks","{total}")
# print("Roll No=","7". zfill(4) )


#program 4
# for(initialization; condition; inc/dec)
# for i in range(5):# i=5
#     print(i)


#program 5
# for(initialization; condition; inc/dec)
# for i in range(1, 11):# i=5
#     print(i*2)#i=4


#program 6
# for i in range(1,11):
#     print(i*2," ",i*3," ",i*4," ",i*5)#i=4
    
#     print()

#     for i in range(1,11):
#         print(i*11," ",i*12," ",i*13," ",i*14)#i=4



#program 7
# name = "recear"
         #012345
# for i in name: #i=6:r
#     print(i)


#program 8
#WAP to remove duplicates
# name = "racear"
# newname=""# race
# for i in name: #i=5:r
#     if i not in newname:
#         newname += i
# print(name)
# print(newname)        



#program 9
# for i in range(10,0,-2):#i =0
#     print(i)


#program 10
#WAP to reverse the string using for loop
# name = "mumbai"
# # 0123456
# newname = ""
# n = len(name)

# for i in range(n - 1, -1, -1):
#     newname += name[i]

# print(newname)


#program 11
#WAP to check for palindrome
# name = "racear"
# print(name)#left to right
# print(name[::-1]) #right to left

# if name == name[::-1]:
#     print("Palindrome String")
# else:
#     print("Not a palindrome string")




