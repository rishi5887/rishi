def  signal(s):

    if s == 'x':
        print('STOP!')
    elif s== 'y':
        print("GET READY")
    elif s == 'z':
        print('GO!')
    else:
        print("THE MACHINE IS BROKEN")
s = input("Enter the color of the signal light{x,y,z}:")
signal(s)