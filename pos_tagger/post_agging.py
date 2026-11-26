import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

def pos_tagger(text):

    tokens=nltk.word_tokenize(text)

    tagged_word=nltk.pos_tag(tokens)

    return tagged_word