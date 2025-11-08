print("Multiplication Table Program")
while True:
    user_input = input("Enter a number: ") 
    user_input2 = input("Max result limit: ")   
    
    try:
        number = int(user_input)
        max_result = int(user_input2)   
        
        if number < 0:
            print("bye bye")
            break 
        
        print(f"Table for {number}:")
        i = 1
        while True:  
            result = number * i
            print(f"{number} × {i} = {result}")
            if result >= max_result:
                break
            i += 1
    except ValueError:
        print(f"'{user_input}' is not a number! Please try again.")
        continue