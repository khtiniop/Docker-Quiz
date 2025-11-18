# analyzer.py
#code start :) 
def count_words(text): #self explanitory
    return len(text.split())

def count_chars(text):
    #counting all characters
    return len(text)

def find_most_common_word(text):
    #return the most common word 
    #retruning like none if there are no words
    words = text.split()
    if not words:
        return None

    counts = {}
    for w in words:
        w = w.lower()
        counts[w] = counts.get(w, 0) + 1
    #word with highest count
    most_word = None
    most_count = 0
    for w in words:
        lw = w.lower()
        if counts[lw] > most_count:
            most_count = counts[lw]
            most_word = lw

    return most_word
#code end : ) 