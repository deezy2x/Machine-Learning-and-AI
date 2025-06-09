### main.py
#!/usr/bin/env python3
import functions as f


 

def main():

    f.get_requirements()

    your_list = f.get_list()

    f.parse_list(your_list)

    f.append_list(your_list)

    f.add_list(your_list)

    f.count_list(your_list)

    f.list_reverse(your_list)

    f.pop_last(your_list)

    f.del_second(your_list)

    f.remove_val(your_list)

    f.clear(your_list)

    new_list = f.get_list2()

    f.print2(new_list)

    f.sort2(new_list)

    f.revsort2(new_list)

 

if __name__ == "__main__":

       main()
