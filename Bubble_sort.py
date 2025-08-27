#Ascending order
list = [5,18,13,2,7,21,34,19,50]
current_element = 0
last = 8
swap = True

while current_element < last and swap == True:
    swap = False
    for item in range(0,last-1-current_element):
        if list[current_element] > list[current_element +1]:
            swap = True
            list[current_element],list[current_element+1] = list[current_element+1],list[current_element]












#sorting means ascending or descending order
# Step 1: Start from the current(first) element of the list 
# Step 2: Compare the current element to the next element in the list 
# Step 3: If the current element is greater than the next element in the list then you swap the elements
# Step 4: Move to the next element
# Step 5: Repeat steps 1-4 until you reach the end of the list
# Step 6: After you've reached the end of the list, you check for any swaps in the pass
# Step 7: If there are swaps then you continue from step 1-5; Else stop the process
# Step 8: Print the new list