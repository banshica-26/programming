# 1.row = int(input("row:"))
# col = int(input("cols:"))
# val = 65
# for i in range(row):
#     for j in range(col):
#         print(chr(val),end=' ')
#     print()
#     val=val+1
#     if val>90:val=65
# -------------- OR---------------

#2
# row = int(input("row:"))
# col = int(input("cols:"))
# val = ord('A')
# for i in range(row):
#     for j in range(col):
#         print(chr(val),end=' ')
#     print()
#     val=val+1
#     if val > ord("Z"): val=ord("A")

#3.
# row = int(input("row:"))
# col = int(input("cols:"))
# for i in range(row):
#     val = ord('A')
#     for j in range(col):
#         print(chr(val),end=' ')
#         val=val+1
#         if val > ord("Z"): val=ord("A")
#     print()

#4.
# row = int(input("row:"))
# col = int(input("cols:"))
# val = ord('A')
# for i in range(row):
#     for j in range(col):
#         print(chr(val),end=' ')
#         val=val+1
#         if val > ord("Z"): val=ord("A")
#     print()

#5.
# row = int(input("row:"))
# col = int(input("cols:"))
# val = ord('A') + row -1
# for i in range(row):
#     for j in range(col):
#         print(chr(val),end=' ')
#         val=val+1
#         if val > ord("Z"): val=ord("A")
#     print()
#     val = val-1
   
#6
# row = int(input("row:"))
# col = int(input("cols:"))
# for i in range(row):
#     val = ord('A') + col-1
#     for j in range(col):
#         print(chr(val),end=' ')
#         val = val-1
#     print()


row = int(input("rows:"))
col = int(input("cols:"))
val = 1
for i in range(row):
    for j in range(col):
        if (i+j)%2==0:
    
            print(val,end= " ")
            val +=1 
            if val > 9 : val = 1

        else:
            print("*",end=" ")
    print()  

     
















# row=int(input("row:"))
# col = int(input("col:"))
# val =1
# for i in range (row):
#     for j in range(col):
#       if (i+j)%2==0:
#          print(val,end =" ")
#          val+=1
#          if val > 9 : val =1 
#       else:
#          print("*",end=" ")
#     print()


# row=int(input("row:"))
# col=int(input("col:"))
# val =1
# for i in range(row):
#     for j in range(col):
#         if j % 2==0:
#             print(val,end=" ")
#             val+=1
#             if val > 9 : val = 1
#         else:
#             print("*",end=" ")
#     print()