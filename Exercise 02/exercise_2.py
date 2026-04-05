#warm up
#restructured Text docstring

def calculate_square_area(side_length):
    """
    Calculate the area of the sqaure

    :param side_length: The length of one side of the square
    :type side_length: float

    returns: the are of the square
    rtypr: Float
    """
    area = side_length**2

    return area

#Google docstring

def calculate_square_area(side_length):
    """
    Calculate the area of the sqaure

    Args:
        side_length(Float): The length of one side of square

    Returns:
        Float: the area of the square
    """
    area = side_length**2

    return area


#Numpy/Scipy docstring

def calculate_square_area(side_length):
    """
     
    Calculate the area of the sqaure

    Parameters
    ----------
    side_length: Float
        The length of one side of square

    Returns
    -------
    Float 
        The area of the square
    """
    
    area = side_length**2

    return area

def sum_of_list(list_1,list_2):
    """
    Calculate the sum of the given list

    Args:
        list_1(list of int): The first list
        list_2(list of int): the second list

    Return:
        result(list of int): the sum of first and and 2nd list
    """
    if len(list_1)!=len(list_2):
        raise ValueError("Input list must have same length")
    
    result=0
    for element_1,element_2 in zip(list_1,list_2):
        result += element_1 + element_2

    return result

list_1=[1,2,3,4,5,6,7,8,9]
list_2=[9,8,7,6,5,4,3,2,1]

total_sum= sum_of_list(list_1,list_2)
print(f"the total sum is = {total_sum}")