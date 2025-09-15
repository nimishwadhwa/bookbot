def get_num_words(book_content):
    return len(book_content.split())

def get_num_chars(book_content):
    num_chars= {}
    for char in book_content:
        if char.lower() in num_chars:
            num_chars[char.lower()] += 1
        else:
            num_chars[char.lower()] = 1
    return num_chars

def get_sorted_chars(num_chars_dict):
    new_dict = []
    for char in num_chars_dict:
        new_dict.append({"char": char,"num":num_chars_dict[char]})
  
    new_dict.sort(reverse=True, key=sort_on)
    return new_dict

def sort_on(items):
    return items["num"]
