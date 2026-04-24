x = 100 # This is a global variable

def grandParent():
    x = 200  # This is a variable in the grandparent function
    
    def parent():
        x = 300  # This is a variable in the parent function
        
        def child():
            nonlocal x  # Declare x as nonlocal to modify it in the parent function
            x += 1
            print("Child x:", x)  # This will print 301

        child()  # Call the child function to see the effect on x
        print("Parent x after calling child:", x)  # This will print 301 after calling child
    
    print("Grandparent x:", x)  # This will print 200

print("Global x:", x)  # This will print 100
grandParent()  # Call the grandparent function to see the scope chain in action