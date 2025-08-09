import random
import typing

if typing.TYPE_CHECKING:
    from ...types_ import QuestionResponse
def generate_answer() -> "QuestionResponse":
    n = random.randint(2, 500)
    numbers = [random.uniform(0, 1000) for _ in range(n)]
    numbers.sort()
    return {
        "arguments": " ".join([str(x) for x in numbers]),
        "expected": numbers[-2] if n > 1 else numbers[0],
    }
    