#Task 1:Reverse List
my_list = [10,20,30,40,50,11]
reversed_list = my_list[::-1]    #reverse the list using slicing
print(reversed_list)

# Output should be: [11,50,40,30,20,10]

#Task 2:Common Elements:l
list1 = [1,2,3,4,5]
list2 = [4,5,6,7,8]
common_elements = [element for element in list1 if element in list2] #list comprehension to find common elements
print(common_elements)

# Output should be: [4, 5]

#Task 3:Unique Elements:
original_list = [1,2,2,3,4,4,5]  #given list
unique_list = []                 #initialize empty list for unique elements
for item in original_list:       #iterate through the original list
    if item not in unique_list:  #check if the item is not already in unique_list
        unique_list.append(item)  #add unique item to the list
        print(unique_list)

# Output should be: [1, 2, 3, 4, 5]

#Task 4:Remove Duplicates:
duplicated_list = [1,2,2,3,4,4,5]  #given list with duplicates
no_duplicates_list = []            #initialize empty list for no duplicates
for item in duplicated_list:       #iterate through the duplicated list
    if item not in no_duplicates_list: #check if the item is not already in no_duplicates_list
        no_duplicates_list.append(item)  #add unique item to the list
        print(no_duplicates_list)

# Output should be: [1, 2, 3, 4, 5]

#Exercise 1: List Concatenation
list_a = [1,2,3]