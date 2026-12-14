"""Phase 1 Practice Exam: Lists, Tuples, Dictionaries, and Sets.

Complete each function or fill in the expected values so all assertions pass.
Run with: python3 phase1_collections_exam.py
"""


def test_list_reverse_and_sort():
    items = ["apple", False, 5, "apple", 3, "six", "seventh", "last one", 8, 9, 10]

    # 1. What does list.reverse() return when called in place?
    return_value_of_reverse = None  # TODO: replace None with expected value
    assert return_value_of_reverse is None

    # 2. Reverse `items` in place and verify the first and last elements
    items.reverse()
    assert items[0] == 10
    assert items[-1] == "apple"

    # 3. Sort `words` by string length (shortest -> longest) without mutating the original
    words = ["elephant", "cat", "hi", "python"]
    sorted_by_len = []  # TODO: use sorted(..., key=...)
    sorted_by_len = sorted(words, key=len)
    assert sorted_by_len == ["hi", "cat", "python", "elephant"]
    assert words == ["elephant", "cat", "hi", "python"]


def test_tuples_and_hashability():
    # 4. Create a single-element tuple containing the string "only_one"
    single_item = ("only_one",)  # TODO: fix single-element tuple syntax
    assert isinstance(single_item, tuple) and len(single_item) == 1

    # 5. Use tuple composite keys in a dictionary for exchange rates
    rates: dict[tuple[str, str], float] = {
        ("NGN", "USD"): 0.00065,
        ("USD", "NGN"): 1538.0,
    }
    pair = ("NGN", "USD")
    assert rates[pair] == 0.00065 # true

    # 6. Why can't a list be a dict key or set element?
    # it is because a list is a mutable object and hence it is not hashable

    # Write a boolean check for whether tuple ("a", "b") vs list ["a", "b"] is hashable:
    def is_hashable(obj: object) -> bool:
        try:
            hash(obj)
            return True
        except TypeError:
            return False

    assert is_hashable(("a", "b")) is True
    assert is_hashable(["a", "b"]) is False  # TODO: keep as False and explain why in a comment
    # it is because list are mutable and hence they can't be hashed


def test_dictionaries():
    user_events = {"login": 4, "view": 12, "logout": 2}

    # 7. Safely read "signup" count with default 0 without raising KeyError
    signup_count = user_events.get("signup", 0)  # TODO: use .get()
    assert signup_count == 0

    # 8. Increment "login" count by 1 using a safe lookup pattern
    user_events["login"] += 1  # TODO: increment cleanly
    assert user_events["login"] == 5

    # 9. Build a frequency dictionary from `tokens`
    tokens = ["go", "py", "go", "rust", "py", "go"]
    #freq: dict[str, int] = {x: tokens.count(x) for x in tokens}
    freq: dict[str, int] = {}
    for x in tokens:
        freq[x] = tokens.count(x)
    # TODO: populate `freq`
    assert freq == {"go": 3, "py": 2, "rust": 1}


def test_sets_and_quirks():
    set_c = {1, 2, 3}
    set_d = {False, True, (1, 2, 3), 4, 3}

    # 10. Compute intersection and union of set_c and set_d
    # Remember: True == 1 and hash(True) == hash(1) in Python!
    intersection_res = set_c & set_d  # TODO: set_c & set_d or set_c.intersection(set_d)
    union_res = set_c | set_d # TODO: set_c | set_d or set_c.union(set_d)

    assert intersection_res == {1, 3}
    assert union_res == {False, True, 2, 3, 4, (1, 2, 3)}

    # 11. Deduplicate incoming IDs while checking membership in O(1) average time
    raw_ids = ["u1", "u2", "u1", "u3", "u2"]
    unique_ids = set(raw_ids)  # TODO: convert raw_ids to a set
    assert len(unique_ids) == 3
    assert "u3" in unique_ids # will give true


if __name__ == "__main__":
    test_list_reverse_and_sort()
    test_tuples_and_hashability()
    test_dictionaries()
    test_sets_and_quirks()
    print("All Phase 1 tests passed!")