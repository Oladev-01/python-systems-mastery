# defining a function
def func(arg):
    pass

# defining funcion with extra arguments
def func_extra(event_name: str, *tags: str, **metadata: object) -> None:
    print("Event: ", event_name)
    print("Tags: ", tags)
    print("metadata: ", metadata)

func_extra("payment_ok", "webhook", "v2", user_id=42, currency="NGN")

# closures- function within a function
def outer_func(factor: int):
    def inner_func(value: int):
        return value * factor

    return inner_func

print("---------------------------")
double = outer_func(2)
triple = outer_func(3)
print(double(5))
print(triple(3))
# print(double.__closure__)

# still on closure modifying the outer variable by calling nonlocal
print("---------------------------")
def make_counter(start: int = 0):
    count = start

    def increment() -> int:
        nonlocal count
        count += 1
        return count
    return increment

counter = make_counter(10)
print(counter())
print(counter())
