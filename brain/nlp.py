def detect_intent(text):

    text = text.lower()

    open_words = ["open", "start", "launch", "run"]
    close_words = ["close", "stop", "quit", "exit"]

    for word in open_words:
        if word in text:
            return "open"

    for word in close_words:
        if word in text:
            return "close"

    if "switch" in text:
        return "switch"

    if "remember" in text:
        return "remember"

    return "unknown"