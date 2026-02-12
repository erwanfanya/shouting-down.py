user_in = input("do you want to shut down your computer ? ")
def shut_down():
    if user_in == ("yes"):
        print("computer shutting down")
    elif user_in==("no"):
        print("abort shutting down")
    else:
        print("sorry")
shut_down()