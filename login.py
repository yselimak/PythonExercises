
temp = 3

while(temp != 0):
    print("enter username: ")
    username = input()
    print("enter password: ")
    password = input()

    if username == "wiener" and password == "peter":
        print("login successful\n")
    elif (username == "" or password == ""):
        print("invalid username or passwordn\n")
    else:
        print("login failed\n")
    temp = temp - 1


