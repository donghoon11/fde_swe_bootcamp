def exactly_twice_ids(ids: list[str]) -> list[str]:
    """
    Returns a list of IDs that appear exactly twice in the input list.

    Args:
        ids (list[str]): A list of string IDs.
    """
    id_counts: dict[str, int] = {}

    for part_id in ids:
        id_counts[part_id] = id_counts.get(part_id, 0) + 1

    result = [part_id for part_id, count in id_counts.items() if count == 2]

    return result
