# Python program to print the Fibonacci series up to n terms using a function

def fibonacci_series(n_terms):
    """
    Prints the Fibonacci series up to n_terms.
    """
    
    # Check for non-positive input
    if n_terms <= 0:
        print("Invalid input. Please enter a positive integer.")
        return # Stop the function
    
    # Initialize the first two terms
    term1 = 0
    term2 = 1
    
    count = 0
    
    # Use a while loop to generate the terms
    while count < n_terms:
        # 1. Print the current term
        # Using end=' ' to print all numbers on the same line
        print(term1, end=' ')
        
        # 2. Calculate the next term
        next_term = term1 + term2
        
        # 3. Update the terms (shift the sequence)
        term1 = term2
        term2 = next_term
        
        
        count = count + 1
    
    # Print a newline at the very end for clean output
    print()


# --- Main Program Execution ---

# 1. Get the number of terms from the user
num_input = input("Enter the number of Fibonacci terms (n): ")

# Convert input to integer
n = int(num_input)

# 2. Call the function
print("Fibonacci Series:")
fibonacci_series(n)