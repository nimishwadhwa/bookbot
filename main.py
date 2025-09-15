from stats import get_num_words,get_num_chars, get_sorted_chars
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) != 2:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    contents = get_book_text(book_path)
    num_words = get_num_words(contents)
    num_chars_dict = get_num_chars(contents)
    sorted_chars = get_sorted_chars(num_chars_dict)

    print_report(book_path,num_words,sorted_chars)    

def print_report(book_path, num_words, sorted_chars):
    print(f"""============ BOOKBOT ============
Analyzing book found at {book_path}...
----------- Word Count ----------
Found {num_words} total words
--------- Character Count -------""")

    for char_dict in sorted_chars:
        if not char_dict["char"].isalpha():
            continue
        print(f"{char_dict['char']}: {char_dict['num']}")

    print("============= END ===============")

if __name__ == "__main__":
    main()
