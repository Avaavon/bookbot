# program's entry point
# and file reading logic

import sys

from stats import (
    total_words, 
    char_count, 
    char_dict_to_sorted_list
)

# takes file path to a book and returns content (strings)
def get_book_text(file_path:str):
    with open(file_path) as f:
        return f.read()
    
def print_report(book_path, word_count:int, sorted_list_tuples:list):
    print("============ BOOKBOT ============\n")
    print(f"Analyzing book found at {book_path}...\n")
    print("----------- Word Count ----------\n")
    print(f"Found {word_count} total words\n")
    print("--------- Character Count -------\n")
    
    for t in sorted_list_tuples:
        if t[0].isalpha():
            print(f"{t[0]}: {t[1]}\n")
    print("============= END ===============")



def main():

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_contents = get_book_text(book_path)
    word_count = total_words(book_contents)
    book_char_dict = char_count(book_contents)
    book_list_tuple = char_dict_to_sorted_list(book_char_dict)

    print_report(book_path,word_count, book_list_tuple)
    
main()