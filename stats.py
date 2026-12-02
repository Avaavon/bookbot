# functions to analyze text



# takes contents/strings and returns word count
def total_words(file_contents: str):
    return len(str.split(file_contents))

# takes contents/strings and returns char dictionary
def char_count(file_contents:str):
    counts = {}
    for c in file_contents:
        c = c.lower()
        counts[c] = 1 + counts.get(c,0)
    return counts

# takes a tuple and returns count value
# ("b", 4868) -> 4868

def sort_on(some_tuple:tuple):
    return some_tuple[1]

# takes a dict[str,int] -> list[tuple[str,int]]

def char_dict_to_sorted_list(char_count:dict):
    list_tuples = []
    for key,val in char_count.items():
        list_tuples.append((key,val))
    sorted_tuples = sorted(list_tuples, reverse=True,key=sort_on)
    return sorted_tuples