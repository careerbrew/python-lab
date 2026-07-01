import random
def find_min_pos(my_list, start):
    # find min value starting from index `start`
    min_pos = start
    for j in range(start + 1, len(my_list)):
        if my_list[j] < my_list[min_pos]:
            min_pos = j
    return min_pos

def sel_sort(my_list, item_count):
    # using algorithm logic to swap the min value with the first value in the unsorted list
    for i in range(item_count - 1):
        min_pos = find_min_pos(my_list, i)
        my_list[i], my_list[min_pos] = my_list[min_pos], my_list[i]
    print(my_list)
#main program
my_list=[]
item_count=int(input("How many elements:"))
for i in range(item_count) :
    my_list.append(random.randint(1,99))
    #my_list.append(int(input("Element:")))
print(f"List before sorting:{my_list}")
print("List after sorting",end=":")
sel_sort(my_list,item_count)
#print("List sorted using built in method ",sorted(my_list))