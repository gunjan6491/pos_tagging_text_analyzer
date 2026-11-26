import nltk
from collections import Counter

def text_analyzer(text):

    tokens=nltk.word_tokenize(text)
    word_count=len(tokens)

    sentences=nltk.sent_tokenize(text)
    sentence_count=len(sentences)

    char_count=len(text)

    lower_token=[word.lower() for word in tokens if word.isalpha()]
    unique_words=len(set(lower_token))

    word_freq=Counter(lower_token)

    return {
    "word_count": word_count,
    "sentence_count": sentence_count,
    "char_count": char_count,
    "unique_words": unique_words,
    "word_frequency": dict(word_freq)
    }

