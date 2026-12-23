def verbing(s):
    if len(s) < 3:
        return s
    if s.endswith("ing"):
        return s[:-3] + "ly"
    return s + "ing"


def not_bad(s):
    not_index = s.find("not")
    bad_index = s.find("bad")
    if not_index != -1 and bad_index != -1 and bad_index > not_index:
        return s[:not_index] + "good" + s[bad_index + 3 :]
    return s
