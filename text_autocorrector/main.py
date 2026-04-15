from src.autocorrect import AutoCorrector

def load_words(filepath):
    with open(filepath, "r") as f:
        return [word.strip().lower() for word in f.readlines()]

def main():
    word_list = load_words("data/words.txt")
    autocorrector = AutoCorrector(word_list)

    print("=== Text Autocorrector ===")
    while True:
        text = input("\nEnter text (or 'exit'): ")
        if text.lower() == "exit":
            break

        corrected = autocorrector.correct_sentence(text)
        print("Corrected:", corrected)

if __name__ == "__main__":
    main()