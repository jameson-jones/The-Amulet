# Forgiving matcher for the climax spell.
# The player has to work out "Marshal! Corpus tuum est puparium meum!" from the
# cabin journal. We want to reward knowing it, not punish typing it perfectly.
# Forgiven: capitalisation, punctuation, accents, extra/missing spaces
# ("corpustuum"), "Marshall", and a few typos. Still required: the right name
# and all five Latin words.

init python:
    import re
    import difflib
    import unicodedata

    def spell_normalise(text):
        text = unicodedata.normalize("NFKD", text or "")
        text = "".join(c for c in text if not unicodedata.combining(c))
        return re.sub(r"[^a-z]", "", text.lower())

    def spell_fuzzy_contains(haystack, needle, threshold):
        # True if some slice of haystack is close enough to needle.
        n = len(needle)
        if not haystack:
            return False
        for size in range(max(1, n - 2), n + 3):
            for start in range(0, max(1, len(haystack) - size + 1)):
                chunk = haystack[start:start + size]
                if difflib.SequenceMatcher(None, chunk, needle).ratio() >= threshold:
                    return True
        return False

    def spell_is_correct(command):
        spoken = spell_normalise(command)
        has_name = spell_fuzzy_contains(spoken, "marshal", 0.85)
        has_phrase = spell_fuzzy_contains(spoken, "corpustuumestpupariummeum", 0.88)
        return has_name and has_phrase
