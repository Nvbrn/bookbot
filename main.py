from stats import book_word_count, book_character_count, book_report_sort
import sys

if len(sys.argv) >= 2:
    filepath = sys.argv[1]
else:
   print("Usage: python3 main.py <path_to_book>")
   sys.exit(1)

def main():
   print(book_word_count(filepath))
   total_characters = (book_character_count(filepath))
   print(book_report_sort(total_characters))

if __name__ == "__main__":
    main()

