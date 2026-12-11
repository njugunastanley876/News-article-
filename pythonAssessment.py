import re
from collections import Counter


def count_specific_word(text: str, word: str) -> int:
    """Count occurrences of a specific word in the text (case-insensitive)."""
    if not text or not word:
        return 0

    words = re.findall(r"\b\w+\b", text.lower())
    target = word.lower().strip()
    return words.count(target)


def identify_most_common_word(text: str) -> str | None:
    """Identify and return the most common word in the text, or None if empty."""
    if not text or not text.strip():
        return None

    words = re.findall(r"\b\w+\b", text.lower())
    if not words:
        return None

    most_common = Counter(words).most_common(1)
    return most_common[0][0] if most_common else None


def calculate_average_word_length(text: str) -> float:
    """Calculate the average length of words excluding punctuation/special chars."""
    if not text or not text.strip():
        return 0

    # Extract alphabetic/alphanumeric word tokens without punctuation or special symbols
    words = re.findall(r"[A-Za-z0-9]+", text)
    if not words:
        return 0

    total_length = sum(len(word) for word in words)
    return total_length / len(words)


def count_paragraphs(text: str) -> int:
    """Count paragraphs separated by empty lines; return 1 for an empty string."""
    if not text or not text.strip():
        return 1

    # Split on one or more blank lines (handles \n\n and whitespace-only blank lines)
    paragraphs = [p for p in re.split(
        r"\r?\n\s*\r?\n", text.strip()) if p.strip()]
    return len(paragraphs) if paragraphs else 1


def count_sentences(text: str) -> int:
    """Count sentences ending with '.', '!', or '?'; return 1 for an empty string."""
    if not text or not text.strip():
        return 1

    # Find sentence-ending punctuation marks
    sentence_endings = re.findall(r"[.!?]+", text)
    return len(sentence_endings) if sentence_endings else 1


def load_article(file_path: str) -> str:
    """Read the contents of the news article file into a string."""
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def analyze_article(text: str, search_word: str = "the") -> None:
    """Run all analysis functions and display the results."""
    specific_count = count_specific_word(text, search_word)
    common_word = identify_most_common_word(text)
    avg_length = calculate_average_word_length(text)
    paragraph_count = count_paragraphs(text)
    sentence_count = count_sentences(text)

    print(f"Count of '{search_word}': {specific_count}")
    print(f"Most common word: {common_word}")
    print(f"Average word length: {avg_length:.2f}")
    print(f"Number of paragraphs: {paragraph_count}")
    print(f"Number of sentences: {sentence_count}")


if __name__ == "_main_":
    # Update the filename to match the exact news article file in your project folder
    article_filename = "news_article.txt"
    try:
        article_text = load_article(article_filename)
        analyze_article(article_text, search_word="the")
    except FileNotFoundError:
        print(
            f"Could not find '{article_filename}'. Place the article file in the same folder "
            "or update 'article_filename' in pythonAssessment.py."
        )
