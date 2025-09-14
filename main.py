from stats import book_word_count, book_character_count

filepath = "books/frankenstein.txt"

def main():
    print(book_word_count(filepath))
    print(book_character_count(filepath))

if __name__ == "__main__":
    main()

