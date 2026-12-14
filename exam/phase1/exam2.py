"""Practice Exam: Control Flow and Functions.

Complete each section or TODO block so all assertions pass.
Run with: python3 control_flow_and_functions_exam.py
"""

def test_conditionals_and_short_circuit():
    # 1. Classify HTTP/worker status codes:
    #    - < 300 -> "ok"
    #    - 429 -> "backoff"
    #    - >= 500 -> "retry_server"
    #    - anything else -> "reject"
    def decide_action(code: int) -> str:
        # TODO: implement if / elif / else logic
        if code < 300:
            return "ok"
        elif code == 429:
            return "backoff"
        elif code >= 500:
            return "retry_server"
        return "reject"

    assert decide_action(200) == "ok"
    assert decide_action(429) == "backoff"
    assert decide_action(503) == "retry_server"
    assert decide_action(404) == "reject"

    # 2. Safe guard without AttributeError/KeyError when payload may be None or missing "role"
    payload_none = None
    payload_guest = {"id": 7}
    payload_admin = {"id": 8, "role": "admin"}

    def is_admin(payload: dict | None) -> bool:
        # TODO: use truthiness / short-circuiting cleanly
        if payload and payload.get("role") == "admin":
            return True
        return False

    assert is_admin(payload_none) is False
    assert is_admin(payload_guest) is False
    assert is_admin(payload_admin) is True


def test_loops_and_controls():
    # 3. Iterate through jobs:
    #    - skip items starting with "skip_" using `continue`
    #    - stop immediately when hitting "STOP" using `break`
    #    - collect executed jobs into `ran`
    jobs = ["job_1", "skip_bad", "job_2", "STOP", "job_3"]
    ran: list[str] = []

    # TODO: write the for loop with continue and break
    for i in jobs:
        if i.strip().startswith("skip_"):
            continue
        elif i.strip().startswith("STOP"):
            break
        else:
            ran.append(i)

    assert ran == ["job_1", "job_2"]

    # 4. Use a `while` loop to find the smallest integer n >= 1 such that n * n > 50
    n = 0
    while True:
        if n * n > 50:
            break
        n += 1
    # TODO: increment `n` in a while loop until n * n > 50
    assert n == 8

    # 5. Use `pass` in a placeholder branch for maintenance mode without syntax errors
    maintenance_mode = False
    status = "normal"
    if maintenance_mode:
        pass  # TODO: keep `pass` as the maintenance branch placeholder
    else:
        status = "normal"
    assert status == "normal"


def test_parameters_defaults_and_args():
    # 6. Fix the mutable default bug: return a new/updated list without sharing state
    #    across calls when `items` is omitted (None).
    def append_item(value: str, items: list[str] | None = None) -> list[str]:
        # TODO: avoid mutating a shared default list
        result = items.copy() if items is not None else []
        result.append(value)
        return result

    first_call = append_item("a")
    second_call = append_item("b")
    assert first_call == ["a"]
    assert second_call == ["b"]

    shared = ["init"]
    third_call = append_item("next", shared)
    assert third_call == ["init", "next"]
    assert shared == ["init", "next"] or shared == ["init"]

    # 7. Write `combine_metrics(*values, scale=1, **labels)` that:
    #    - sums `values` and multiplies by `scale`
    #    - returns a tuple: (scaled_total, labels)
    def combine_metrics(*values: int, scale: int = 1, **labels: str):
        # TODO: implement
        total_val = sum(i for i in values)
        scaled_total = total_val * scale
        return scaled_total, labels

    total, meta = combine_metrics(10, 20, 30, scale=2, env="prod", service="api")
    assert total == 120
    assert meta == {"env": "prod", "service": "api"}


def test_closures_and_late_binding():
    # 8. Build a closure `make_accumulator(start=0)` that returns an `add(delta)`
    #    function updating `total` via `nonlocal` and returning the new `total`.
    def make_accumulator(start: int = 0):
        total = start

        def add(delta: int) -> int:
            # TODO: use nonlocal to update `total`
            nonlocal total 
            total += delta
             
            return total

        return add

    acc = make_accumulator(100)
    assert acc(25) == 125
    assert acc(-10) == 115

    # 9. Fix late binding in a loop: create 4 adder functions so `adders[k](10)`
    #    equals `10 + k` for k in 0..3.
    adders = []
    for k in range(4):
        # TODO: capture current `k` value rather than final loop variable
        adders.append(lambda x, k=k: x + k)

    assert [fn(10) for fn in adders] == [10, 11, 12, 13]


if __name__ == "__main__":
    test_conditionals_and_short_circuit()
    test_loops_and_controls()
    test_parameters_defaults_and_args()
    test_closures_and_late_binding()
    print("All Control Flow & Functions exam tests passed!")