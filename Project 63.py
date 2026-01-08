# Get user input
num_input = input("Enter a whole or decimal number: ")

# Check if input is decimal or whole number
if '.' in num_input:
    # Handle decimal numbers
    decimal_num = float(num_input)
    # Convert to integer by removing decimal part
    int_num = int(decimal_num)
    print(f"Number: {decimal_num}")
else:
    # Handle whole numbers
    int_num = int(num_input)
    print(f"Number: {int_num}")

# Convert to binary and remove the '0b' prefix
binary_form = bin(int_num)[2:]
print(f"Binary form: {binary_form}")

# Count the number of 1s (Method 1: Using count())
count_ones = binary_form.count('1')
print(f"Number of 1s in binary: {count_ones}")

# Alternative method (Python 3.10+): Using bit_count()
# count_ones_alt = int_num.bit_count()
# print(f"Number of 1s (using bit_count()): {count_ones_alt}")