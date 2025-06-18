### functions.py

def get_requirements():


def get_list():

    list1 = [1, 'test', 3.14, True]

    return list1

 

def parse_list(list1):

        print(list1)

 

def append_list(list1):

    list1.append('@') #append @ to end of list1#

    print( list1)

 

def add_list(list1):

    list1 = [6] + list1 # Insert 6 to front of list1#

    print(list1)

 

 

def count_list(list1):

    print (len(list1))

 

def list_reverse(list1):

    list1.reverse()  #print list1 in reverse#

    print(list1)

 

def pop_last(list1):

    list1.pop()

    print(list1)

 

def del_second(list1):

   

    del list1[1]

    print(list1)

 

def remove_val(list1):

   

    list1.remove(3.14)

    print(list1)

 

def clear(list1):

    list1.clear()

    print(list1)

 

def get_list2():

    list2 = ['test', 'a', 'new', 'list']

    return list2

 

def print2(list2):

    print(list2)

 

def sort2(list2):

   

    list2.sort()

    print(list2)

 

def revsort2(list2):

  

    list2.sort(reverse=True)

    print(list2)

 
