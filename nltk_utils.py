import torch
import nltk
#nltk.download()
#nltk.download('punkt')
from nltk.tokenize import word_tokenize
from nltk.stem.porter import PorterStemmer

import numpy as np


stemmer = PorterStemmer()

def tokenize (sentences):
    return  word_tokenize(sentences)

def stem(word):
    return stemmer.stem(word.lower())

def bag_of_words(tokenized_sentence, all_words):
    '''
    Pasas el tokenized vs all words a 1,0,0,1,1 
    para comparar si las palabras son parecidas
    '''
    tokenized_sentence = [stem(w) for w in tokenized_sentence]
    bag = np.zeros(len(all_words), dtype=np.float32)
    for idx, w in enumerate(all_words):
        if w in tokenized_sentence:
            bag[idx] = 1.0

    return bag

