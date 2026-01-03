def check_numbers():
    #loop to run throught the program
    while True:#as long as the code is still running
        #input
        user_input = input("Enter a number (or 'exit' to quit): ")
        #typed exit
        if user_input.lower() == 'exit':
            print("Exiting the program.")
            break#stop the loop
        #no input
        if user_input.strip() == '':
            pass #code will proceed
            print("No input provided. Please enter a number.")
            continue#restart the loop
        #checking if the input is a number
        if not user_input.isdigit():
            print("Invalid input. Please enter a valid number.")
            continue#restart the loop
        #convert input to integer
        number = int(user_input)
        #check if the number is even
        if number % 2 == 0:
            print(f"The number {number} is even.")
            continue
        else:
            print(f"The number {number} is odd.")
    #output of the function
    return "Function ended after odd number"
result = check_numbers()
print(result)