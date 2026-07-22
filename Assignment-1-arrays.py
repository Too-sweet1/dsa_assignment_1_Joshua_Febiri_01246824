from collections import Counter
from typing import Any, List, Optional


def identify_top_attendee(records: List[Any]) -> Optional[Any]:
    """Determines which student ID occurs most frequently in the dataset."""
    if not records:
        return None

    # Counter automatically tallies frequencies and finds the most common item
    tally = Counter(records)
    return tally.most_common(1)[0][0]


def remove_duplicates_preserve_order(records: List[Any]) -> List[Any]:
    """Filters out repeating IDs while maintaining initial relative sequence."""
    # Modern Python dicts maintain insertion order, making them ideal for fast deduplication
    return list(dict.fromkeys(records))


def locate_first_singleton(records: List[Any]) -> Optional[Any]:
    """Finds the first entry in the list that has no duplicates."""
    counts = Counter(records)
    
    # Next yields the first match where count is 1, defaulting to None if non-existent
    return next((student_id for student_id in records if counts[student_id] == 1), None)


def possesses_matching_window_sum(records: List[int], target_val: int) -> bool:
    """Uses a dynamic sliding window to check for a contiguous block matching target_val."""
    if not records or target_val < 0:
        return False

    running_sum = 0
    left_pointer = 0

    for right_pointer, val in enumerate(records):
        running_sum += val

        # Shrink window from the left if running total exceeds target
        while running_sum > target_val and left_pointer <= right_pointer:
            running_sum -= records[left_pointer]
            left_pointer += 1

        if running_sum == target_val:
            return True

    return False


if __name__ == "__main__":
    student_logs = [1023, 1050, 1023, 1102, 1050, 1023, 1201, 1102, 1300, 1023]
    target = 2303

    print(f"Most frequent student: {identify_top_attendee(student_logs)}")
    print(f"Unique registrations: {remove_duplicates_preserve_order(student_logs)}")
    print(f"First non-repeated student: {locate_first_singleton(student_logs)}")
    print(f"Subarray with target sum exists: {possesses_matching_window_sum(student_logs, target)}")
