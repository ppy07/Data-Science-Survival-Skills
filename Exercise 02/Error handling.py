"""
syntax
Try:
    the command or code which u want to test
except "error to be raised":
    the command if it doesnt work what error to be raised
finally:
    whether to know if the program has come till this part

"""

def divide(a,b):
    """
    the program to divide
    """
    try:
        result=a/b

    except ZeroDivisionError:
        print("Error division by error")
    else:
        print(f"Result is : {result}")

    finally:
        print("the code is executed")

divide(8,0)

