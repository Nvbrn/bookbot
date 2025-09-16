def get_book_text(filepath):

    with open(filepath) as f:
        file_contents = f.read()
    
    return file_contents

def book_word_count(filepath):
    with open(filepath) as f:
        word_count = len(f.read().split())
        return (f"Found {word_count} total words")

def book_character_count(filepath:str) -> dict[str,int]:

    char_count:dict[str,int] = {}

    with open(filepath) as f:
        file_contents = f.read().lower()

        for character in file_contents:
            char_count[character] = char_count.get(character, 0) + 1
        
    return char_count


def book_report_sort(character_counts):
    sorted_list = []

    for character in character_counts:
        if character.isalpha():
            sorted_list.append({
                "char": character,
                "num": character_counts[character]
            })

    sorted_list.sort(reverse=True, key=lambda item: item["num"])

    # Build a formatted string
    output = ""
    for item in sorted_list:
        output += f"{item['char']}: {item['num']}\n"

    return output


