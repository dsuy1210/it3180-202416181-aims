def search_by_category(items, category):
    """Return DVDs matching category (case-insensitive)."""
    target = category.lower()
    return [dvd for dvd in items if dvd.category and target in dvd.category.lower()]


def search_by_title(items, keyword):
    """Return DVDs whose title contains keyword."""
    return [dvd for dvd in items if keyword.lower() in dvd.title.lower()]
