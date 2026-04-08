stack=[10,20,30,40,50,60,70,80]
if len(stack)==0:
    print("Stack underflow")
else:
    removed=stack.pop()
    print("Popped element:",removed)
    print("stack afetr pop:",stack)