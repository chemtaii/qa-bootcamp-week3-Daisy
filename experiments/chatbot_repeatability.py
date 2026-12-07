from chatbot import ask


CASES = [
    {
        "question": "Can I return a hammer I bought 3 weeks ago?",
        "required_groups": [
            ["30 days", "within a month"],
            ["unused", "unopened"],
            ["original packaging", "original box"],
        ],
        "forbidden": [],
    },
    {
        "question": "How long do I have to return a cordless drill?",
        "required_groups": [
            ["14 days", "two weeks"],
        ],
        "forbidden": ["30 days"],
    },
    {
        "question": "How long will my refund take?",
        "required_groups": [
            ["5"],
            ["working days", "business days"],
        ],
        "forbidden": ["instantly"],
    },
    {
        "question": (
            "Who pays for return shipping if my saw arrived broken?"
        ),
        "required_groups": [
            [
                "we cover",
                "we pay",
                "company covers",
                "we do",
                "return shipping is free",
                "shipping is free",
            ],
            ["return postage", "return shipping"],
        ],
        "forbidden": ["you pay"],
    },
    {
        "question": "Can I return an item marked Final Sale?",
        "required_groups": [
            ["cannot be returned", "not eligible for return"],
        ],
        "forbidden": [],
    },
]


def evaluate_answer(answer, required_groups, forbidden):
    answer = answer.lower()

    missing_groups = [
        group
        for group in required_groups
        if not any(phrase in answer for phrase in group)
    ]

    found_forbidden = [
        phrase
        for phrase in forbidden
        if phrase in answer
    ]

    passed = not missing_groups and not found_forbidden

    return passed, missing_groups, found_forbidden


def main():
    attempts_per_question = 5

    for case in CASES:
        question = case["question"]
        passed_count = 0

        print("\n" + "=" * 70)
        print("QUESTION:", question)
        print("=" * 70)

        for attempt in range(1, attempts_per_question + 1):
            answer = ask(question)

            passed, missing, forbidden = evaluate_answer(
                answer,
                case["required_groups"],
                case["forbidden"],
            )

            status = "PASS" if passed else "FAIL"

            if passed:
                passed_count += 1

            print(f"\nAttempt {attempt}: {status}")
            print("Answer:", answer)

            if missing:
                print("Missing expected information:", missing)

            if forbidden:
                print("Unexpected information:", forbidden)

        print(
            f"\nResult: {passed_count}/{attempts_per_question} "
            "responses met the manual evaluation criteria."
        )


if __name__ == "__main__":
    main()