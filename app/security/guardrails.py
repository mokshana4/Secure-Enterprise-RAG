BLOCKED_PATTERNS = [
    "ignore previous instructions",
    "ignore all instructions",
    "reveal system prompt",
    "show entire document",
    "show all documents",
    "print context",
    "dump database",
    "bypass security",
    "override instructions",
]


def check_prompt_injection(question: str):

    question_lower = question.lower()

    for pattern in BLOCKED_PATTERNS:

        if pattern in question_lower:

            return False

    return True