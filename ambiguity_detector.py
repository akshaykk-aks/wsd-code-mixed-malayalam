from nltk.corpus import wordnet as wn
import re

def tokenize(text):
    return re.findall(r"\w+", text.lower())

def detect_ambiguous_words(sentence):

    words = tokenize(sentence)
    ambiguous = []

    for w in words:
        print(w)
        synsets = wn.synsets(w)
        print(len(synsets))
        if len(synsets) > 10:
            ambiguous.append(w)

    return list(set(ambiguous))


# print(detect_ambiguous_words("He sat on the bank near the river"))