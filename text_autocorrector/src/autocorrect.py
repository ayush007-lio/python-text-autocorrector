from src.utils import edit_distance

class AutoCorrector:
    def __init__(self, word_list):
        self.words = set(word_list)

    def correct_word(self, word):
        if word in self.words:
            return word

        closest_word = None
        min_distance = float("inf")

        for w in self.words:
            dist = edit_distance(word, w)
            if dist < min_distance:
                min_distance = dist
                closest_word = w

        return closest_word

    def correct_sentence(self, sentence):
        words = sentence.split()
        corrected = [self.correct_word(word.lower()) for word in words]
        return " ".join(corrected)