def get_book_text(filepath):

    with open(filepath) as f:
        file_contents = f.read()
    
    return file_contents

def book_word_count(filepath):
    with open(filepath) as f:
        word_count = len(f.read().split())
        return (f"{word_count} words found in the document")

def book_character_count(filepath:str) -> dict[str,int]:

    char_count:dict[str,int] = {}

    with open(filepath) as f:
        file_contents = f.read().lower()

        for character in file_contents:
            char_count[character] = char_count.get(character, 0) + 1
        
    return char_count