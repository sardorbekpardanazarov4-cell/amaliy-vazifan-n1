def emphasise(text):
    
    words = text.split()

    new_words = []
    for w in words:
        if len(w) > 0:
            new_word = w[0].upper() + w[1:].lower()
            new_words.append(new_word)
        else:
            new_words.append(w)

    
    return ' '.join(new_words)



assert emphasise("hello world") == "Hello World"
assert emphasise("GOOD MORNING") == "Good Morning"
assert emphasise("99 red balloons!") == "99 Red Balloons!"


