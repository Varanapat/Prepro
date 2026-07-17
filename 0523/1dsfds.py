def code():
    """Helping you find the code"""
    # Read four characters from input and store their ASCII values in a list
    chars = [ord(input()) for _ in range(4)].upper()
    
    # Calculate the shift for each character and store in a list
    shifts = [abs((char // 10) % 10 - char % 10) * 2 for char in chars]
    
    # Read the direction of the shift
    move = input("Enter direction (RIGHT/LEFT): ").upper()
    
    # Apply the shift based on the direction
    if move == "RIGHT":
        for i in range(len(chars)):
            chars[i] += shifts[i]  # Apply the shift to each character
    elif move == "LEFT":
        for i in range(len(chars)):
            chars[i] -= shifts[i]  # Apply the shift to each character
    
    # Convert ASCII values back to characters
    result = [chr(char) for char in chars]
    
    # Print the result
    print("-".join(result))

code()