import sys

# Check command-line arguments
if len(sys.argv) > 1:
    script_name = sys.argv[0]
    scores = list(map(int, sys.argv[1:]))
    print("User provided scores")
else:
    script_name = sys.argv[0]
    scores = [50, 60, 70, 80, 90]
    print("No input given - using default scores")

# Calculate sum and average
total = sum(scores)
average = total / len(scores)

# Calculate maximum and minimum
maximum = max(scores)
minimum = min(scores)

# Display output
print("Script Name:", script_name)
print("Scores:", scores)
print("Sum of Scores:", total)
print("Average Score:", average)
print("Maximum Score:", maximum)
print("Minimum Score:", minimum)