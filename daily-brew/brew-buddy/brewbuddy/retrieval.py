"""Keyword retrieval: score every entry, keep at most the best three."""
import re

STOPWORDS = set(
    "a an the is are am was be to of in on for and or i my me we you your it this that "
    "do does did can could will would how what when where which with from have has had "
    "please hai hain ka ki ke ko se mein kya aur".split()
)


def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    # Crude plural stemming: "orders" -> "order".
    return {w[:-1] if len(w) > 3 and w.endswith("s") else w for w in words if w not in STOPWORDS}


def score(question_tokens, entry):
    keywords = tokenize(" ".join(entry["keywords"]))
    body = tokenize(entry["title"] + " " + entry["content"]) - keywords
    return 3 * len(question_tokens & keywords) + len(question_tokens & body)


def retrieve(question, entries, top_k=3, min_score=3):
    """Return up to top_k entries; an empty list means nothing relevant was found."""
    tokens = tokenize(question)
    ranked = sorted(((score(tokens, e), e) for e in entries), key=lambda pair: -pair[0])
    if not ranked or ranked[0][0] < min_score:
        return []
    cutoff = max(min_score, ranked[0][0] / 2)  # drop weak matches that only add tokens
    return [entry for points, entry in ranked[:top_k] if points >= cutoff]
