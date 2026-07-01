import random
def sel_sort(my_list):
#using algorithm logic
    for i in range(len(my_list)-1):
        min_pos=i
        for j in range(i+1,len(my_list)):
            if my_list[j]<my_list[min_pos]:
                min_pos=j
        my_list[i],my_list[min_pos]=my_list[min_pos],my_list[i]
    print(my_list)
#main program
my_list=[]
item_count=int(input("How many elements:"))
for i in range(item_count) :
    my_list.append(random.randint(1,99))
    #my_list.append(int(input("Element:")))
print(f"List before sorting:{my_list}")
print("List after sorting",end=":")
sel_sort(my_list)
#print("List sorted using built in method ",sorted(my_list))