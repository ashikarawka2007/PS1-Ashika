x = input("Press E to encode and D to decode ")
if x == 'E':
    m1 = input("Write the message to encode ")
    for i in range(0, len(m1)):
        if ord(m1[i])>=65 and ord(m1[i])<=87 or ord(m1[i])>=97 and ord(m1[i])<=119: 
            print(chr(ord(m1[i])+3), end="") 
        elif ord(m1[i])>87 and ord(m1[i])<=90 or ord(m1[i])>119 and ord(m1[i])<=122:
            print(chr(ord(m1[i])-23), end="") 
        else:
            print(chr(ord(m1[i])), end="")
elif x == 'D':
    m2 = input("Write the message to decode ")
    for i in range(0, len(m2)):
        if ord(m2[i])>=68 and ord(m2[i])<=90 or ord(m2[i])>=100 and ord(m2[i])<=122: 
            print(chr(ord(m2[i])-3), end="") 
        elif ord(m2[i])<68 and ord(m2[i])>=65 or ord(m2[i])<100 and ord(m2[i])>=97:
            print(chr(ord(m2[i])+23), end="") 
        else:
            print(chr(ord(m2[i])), end="")
