import random
import string
import typing

if typing.TYPE_CHECKING:
    from ...types_ import QuestionResponse
    
def generate_answer() -> "QuestionResponse":
    generate_lines = random.randint(1, 100)
    lines = []
    for _ in range(generate_lines):
        characters = random.randint(1, 10000)
        lines.append("".join([random.choice(string.printable) for _ in range(characters)]))
    number = 0
    for line in lines: 
        for char in line:
            if char.isnumeric():
                number += 1
                break
    lines.append("#") # stopper
    lalalal = "\n".join(lines)
    return {
        "arguments": lalalal,
        "expected": number,
    }