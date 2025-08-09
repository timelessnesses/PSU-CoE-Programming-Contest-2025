import random
import typing
import string

if typing.TYPE_CHECKING:
    from ...types_ import QuestionResponse

def generate_answer() -> "QuestionResponse":
    generate_lines = random.randint(1, 100)
    lines: list[str] = []
    for _ in range(generate_lines):
        characters = random.randint(1, 10000)
        lines.append("".join([random.choice(string.printable) for _ in range(characters)]))
    lines.append("#") # stopper
    lalalal = "\n".join(lines)
    return {
        "arguments": lalalal,
        "expected": "\n".join(map(lambda x: "".join(reversed(x)), lines)),
    }