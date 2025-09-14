def get_book_text(filepath):

    with open(filepath) as f:
        file_contents = f.read()
    
    return file_contents

def book_word_count(filepath):
    with open(filepath) as f:
        word_count = len(f.read().split())
        return (f"{word_count} words found in the document")

def main():
    print(book_word_count("books/frankenstein.txt"))

if __name__ == "__main__":
    main()

