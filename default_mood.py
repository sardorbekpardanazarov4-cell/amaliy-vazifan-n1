def mood_today(mood="neutral"):
    return f"Today, I am feeling {mood}"



assert mood_today("happy") == "Today, I am feeling happy"
assert mood_today("sad") == "Today, I am feeling sad"
assert mood_today() == "Today, I am feeling neutral"
