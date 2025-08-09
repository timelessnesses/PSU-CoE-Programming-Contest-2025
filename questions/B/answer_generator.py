import random
import typing

if typing.TYPE_CHECKING:
    from ...types_ import QuestionResponse

def generate_answer() -> "QuestionResponse":
    generate_numbers = random.randint(5, 1000)
    new_line_chance = 0.3
    numbers: list[float | typing.Literal["\n"]] = []
    for _ in range(generate_numbers):
        if random.random() < new_line_chance:
            numbers.append("\n")
        numbers.append(random.uniform(-10000, 10000))
    return {
        "arguments": " ".join([str(x) for x in numbers]),
        "expected": format((sum(map(lambda x: x**2 if x != "\n" else 1, numbers))) / generate_numbers, "{:.2f}"),
    }