"""
Takes in list of numbers [1,2,3,4]
process the list and return a dictionary of the key and value pairs for the following information
{
    "count" : 4
    "min" : 1
    "max" : 4
    "sum" : 10
    "average" : 2.xx
}

Tkes the input from the terminal
"""

## Analyze this function for a single responsibility perspective

def summarize_data(numbers):
    #If numbers list is empty
    if not numbers:
        return{"error" : "No data provided"}
    #Reference units
    total = 0
    count = 0
    smallest = float('inf')
    largest = float('-inf')

## special string 
# 'inf'. inf = The largest possible value 
# '-inf' . -inf = The smallest possible value

    #loop list
    for num in numbers:
        #get a total(additional operator)
        total += num
        count += 1
        if num < smallest:
            smallest = num
        if num > largest:
            largest = num

    average = total / count

#dictionary
    op_dict = {
        "count" : count,
        "sum" : total,
        "min" : smallest,
        "max" : largest,
        "average" : round(average,2)
    }
    return op_dict

##In built variables _name_ and _main_
if __name__ == "__main__":

    # Pick up the list from the user
    user_input = input("Enter numbers seperated by commas :: ")
    #Split and convert to floats
    #Try(Try executing) and except(Graciously handles any errors that arises without causing any module crash) statements
    
    try:
        #take users input and return as list
        #Split() is an inbuilt string method that trancates relative to symbol/char given
        #Strip() is an inbuilt string method that removes extra white spaces,illegal charactersets / A-Z
        numbers = [float(x.strip()) for x in user_input.split(",") if x.strip()]

        result = summarize_data(numbers)
        print(result)

    except ValueError:
        print("Please enter Numeric Numbers only")