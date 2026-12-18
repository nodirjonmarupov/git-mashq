print("hello world")
print("hay pytohn")
print("hi gemini ")
print("love me")


def add(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
       raise TypeError("a and b must be int")
    return a + b


def subtract(a: int, b: int) -> int:
    return a - b

def multiply(a: int, b: int) -> int:
    return a * b

print("salom dunyo")
