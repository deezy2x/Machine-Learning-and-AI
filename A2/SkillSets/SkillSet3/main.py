import set_functions as sf

def main():
    set1, set2, set3 = sf.create_sets()
    sf.print_set_info(set1, set2, set3)
    sf.modify_set(set1)

if __name__ == "__main__":
    main()