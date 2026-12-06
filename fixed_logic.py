def find_max(scores):
    """Return the largest score in a non-empty list."""
    biggest = scores[0]
    for score in scores[1:]:
        if score > biggest:
            biggest = score
    return biggest


def count_pass(scores, cutoff=60):
    """Count scores that meet or exceed the cutoff."""
    return sum(score >= cutoff for score in scores)
