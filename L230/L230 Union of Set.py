# Create the two sets of two guest lists
set1 = {'A', 'B', 'C', 'D', 'E'}
set2 = {'B', 'D', 'V', 'X', 'Y', 'Z'}

# Find union of thw sets
union = set1.union(set2)

# Converting set into list
# to find total guest to be invited in the party
total_guest = list(union)

print(f"Total guest to be invited in party are : {len(total_guest)}")
print(f"Guest List : {total_guest}")