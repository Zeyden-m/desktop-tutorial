size=3
top=""
for i in range (4*size+2): 
    top=top+ " "
#this loop chosses the width of the top
for i in range(2*size-1):
    top=top +"|"

#this loop determines the hight of the top
for i in range(0,size*2-2):
    print(top)
middle=""
for i in range (4*size):
    middle=middle+" "
#the loop determines the width 
for i in range(2*size+3):
    middle=middle +"~"

#The hight of middle
for i in range(0,7*size-11):
    print(middle)
slope=""
slope_hight=size-1
maxs_spaces=3*size-6
spaces_removed=3
minmum_width=2*size+6
width_removed=3
#hight of slope
for layer in range(0,slope_hight):
    slope=""
    for i in range(maxs_spaces-layer*3):
        slope=slope+" "
    slope=slope+"/"
    for i in range(minmum_width+layer*3):
        slope=slope+"\"'"
    slope=slope+"\"\\"
    print (slope)
#width of base
base="/"
for i in range(5*size):
    base=base+"\"O"
#Ending
base=base+"\"\\"
#Hight of base    
for i in range (0,size):
    print(base)