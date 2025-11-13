def parse_input(user_input):
    """Convert the comma seperated string to the list of the floating numbers"""
    try:
        numbers = [float(x.strip())for x in user_input.split(",") if x.strip()]
        return numbers
    except ValueError:
        #Value Error = indicates wrong argument was passed for the function
        #user_input = "Jane,6,Joseph,brian"
        print("Enter only numeric value")
        return[]

def summarize_data(numbers):
    """compute the count,min,max,sum,average"""
    if not numbers:
        return{'error': "No numbesr data provided"}
    #python math methods - count,sum,min,max,average
    total = sum(numbers)    #Sum = Sums up the elements in a list of integers/list of floats
    count = len(numbers)
    smallest = min(numbers)
    largest = max(numbers)
    average = round(total / count,2)   #Returns a float value with a determined accuracy
    return{
        'count' : count,
        'total' : total,
        'min' : smallest,
        'max' : largest,
        'average' : average,
    }

def display_result(result):
    """Display the summarized dictionary in a readable way"""
    print("Summary of your data: ")
    for key,value in result.items():
        print(f"The {key} is {value}")

#First function, main entry function
def main():
    """Main function: handle input and output printing"""
    user_input = input("Enter numbers seperated by commas:  ")
    #Pass user input to the  modular function that handles cleaning of the project
    numbers = parse_input(user_input)
    print(numbers)
    result = summarize_data(numbers)
    print(result)
    display_result(result)

if __name__ == "__main__":
    main()