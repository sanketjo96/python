y = 500 # This is another global variable

def _grandParent():
    y = 600  # This is a variable in the grandparent function
    
    def _parent():
        y = 700  # This is a variable in the parent function
        
        def _child():
            global y  # Declare y as global to modify it in the parent function
            y += 1
            print("Child y:", y)  # This will print 501

        _child()  # Call the child function to see the effect on y
        print("Parent y after calling child:", y)  # This will print 700 after calling child
    
    _parent()  # Call the parent function to see the effect on y
    print("Grandparent y:", y)  # This will print 600

_grandParent()  # Call the grandparent function to see the scope chain in action
print("Global y:", y)  # This will print 501