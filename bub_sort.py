import random
def bub_sort(my_list,item_count):
    for i in range(item_count):
        for j in range(0,item_count-i-1):
            if(my_list[j]>my_list[j+1]):
                my_list[j],my_list[j+1]=my_list[j+1],my_list[j]
        print(f"List during sorting:{my_list}")
    print(my_list)
#main program
my_list=[]
item_count=int(input("How many elements:"))
for i in range(item_count) :
    my_list.append(random.randint(1,99))
    #my_list.append(int(input("Element:")))
print(f"List before sorting:{my_list}")
bub_sort(my_list,item_count)
