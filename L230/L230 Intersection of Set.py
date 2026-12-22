# Create the two sets of two guest lists
set1 = {'A', 'B', 'C', 'D', 'E'}
set2 = {'B', 'D', 'V', 'X', 'Y', 'Z'}

# Find intersection of two sets
intersection = set1.intersection(set2)

# Converting set into list
# to find total guest to be invited in the party
total_guest = list(intersection)

print(f"Total common friends to be invited in party are : {len(total_guest)}")
print(f"Common friend List : {total_guest}")