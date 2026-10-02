# Input list
numbers = [12, 5, 8, 21, 30, 17, 4]

# Define the analysis function
def analyze_numbers(nums):
    # Handle empty list edge case
    if not nums:
        print("The list is empty.")
        return
    
    # Initialize variables using the first element in the list
    largest = nums[0]
    smallest = nums[0]
    total_sum = 0
    even_count = 0
    odd_count = 0
    
    # Loop through the numbers
    for num in nums:
        # Check for largest and smallest
        if num > largest:
            largest = num
        if num < smallest:
            smallest = num
            
        # Add to sum
        total_sum += num
        
        # Check for even or odd
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
            
    # Calculate average
    average = total_sum / len(nums)
    
    # Display results
    print(f"Largest number: {largest}")
    print(f"Smallest number: {smallest}")
    print(f"Sum: {total_sum}")
    print(f"Average: {average:.2f}") # Rounds to 2 decimal places to match 13.86
    print(f"Even numbers: {even_count}")
    print(f"Odd numbers: {odd_count}")

# Call the function
analyze_numbers(numbers)