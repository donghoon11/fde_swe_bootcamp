def duplicate_ids(ids: list[str]) -> list[str]:
    """
    Returns a list of duplicate IDs from the input list.

    Args:
        ids (list[str]): A list of string IDs.
    """
    seen = set()
    duplicates = set()

    for id in ids:
        if id in seen:
            duplicates.add(id)
        else:
            seen.add(id)

    result = []

    for part_id in ids:
        if part_id in duplicates:
            result.append(part_id)
            duplicates.remove(part_id)

    return result