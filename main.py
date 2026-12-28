class Employee : 
    def __init__(self):
        print ("Employee Created!!")

    def __del__(self):
        print ("Destructor is CALLED!!" )


def Create_obj():
    print ("Making A OBJECT.......")
    obj = Employee()
    print ("Function has ENDED")
    return obj

print ("Create.obj() Function is CALLED!")
Val = Create_obj()
print ("Program ended........")   