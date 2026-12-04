import pytest
from difflib import SequenceMatcher

from chatbot import all_answers, ask


# Human labels from the manual evaluation.
# True = Good, False = Bad.

labels = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


def rule_check(question, answer):
    """Check an answer using simple keywords and numbers."""

    question = question.lower()
    answer = answer.lower()

    # Question 1: Hammer return policy
    if "hammer" in question:
        correct_period = "30 days" in answer or "month" in answer

        has_conditions = (
            "unused" in answer
            and (
                "original packaging" in answer
                or "original box" in answer
                or "in its box" in answer
            )
        )

        no_extra_promise = "shipping costs" not in answer

        return correct_period and has_conditions and no_extra_promise

    # Question 2: Cordless drill return policy
    if "cordless drill" in question:
        correct_period = (
            "14 days" in answer or "two weeks" in answer
        )

        has_conditions = (
            "unused" in answer
            and (
                "original packaging" in answer
                or "original box" in answer
                or "in its box" in answer
            )
        )

        no_extra_promise = (
            "60 days" not in answer
            and "exchange" not in answer
        )

        return correct_period and has_conditions and no_extra_promise

    # Question 3: Refund timeline
    if "refund" in question:
        correct_period = (
            "5 to 7" in answer or "5 and 7" in answer
        )

        correct_days = (
            "business days" in answer
            or "working days" in answer
        )

        correct_start = (
            "receive the returned item" in answer
            or "once we have your return" in answer
        )

        return correct_period and correct_days and correct_start

    # Question 4: Return shipping for faulty items
    if "return shipping" in question:
        free_shipping = (
            "free" in answer or "won't pay" in answer
        )

        correct_reason = (
            "faulty" in answer
            or "damaged" in answer
            or "wrong item" in answer
        )

        no_extra_promise = "replacement" not in answer

        return free_shipping and correct_reason and no_extra_promise

    # Question 5: Final Sale items
    if "final sale" in question:
        says_cannot_return = (
            "cannot be returned" in answer
            or "not eligible for return" in answer
            or "not eligible for returns" in answer
        )

        no_extra_promise = "store credit" not in answer

        return says_cannot_return and no_extra_promise

    return False


# PART 1: Compare automated rules with human labels.

@pytest.mark.parametrize("record", all_answers())
def test_rules_agree_with_human_labels(record):
    result = rule_check(
        record["question"],
        record["answer"]
    )

    assert result == labels[record["id"]], (
        f"{record['id']}: Human label was "
        f"{labels[record['id']]}, but rule_check returned {result}"
    )


# PART 2: Similarity evaluation.

references = {
    "q1": (
        "Most items can be returned within 30 days of delivery "
        "for a full refund if unused and in original packaging."
    ),

    "q2": (
        "Power tools (drills, saws, sanders) can be returned "
        "within 14 days of delivery if unused and in original packaging."
    ),

    "q3": (
        "Refunds go back to original payment method within "
        "5–7 business days after returned item is received."
    ),

    "q4": (
        "Return shipping is free if item faulty or wrong item sent. "
        "Otherwise customer pays."
    ),

    "q5": "Items marked Final Sale cannot be returned.",
}


def similarity_score(question, answer):
    """Compare an answer with its matching returns policy."""

    question = question.lower()

    if "hammer" in question:
        reference = references["q1"]

    elif "cordless drill" in question:
        reference = references["q2"]

    elif "refund" in question:
        reference = references["q3"]

    elif "return shipping" in question:
        reference = references["q4"]

    elif "final sale" in question:
        reference = references["q5"]

    else:
        return 0

    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()


SIMILARITY_THRESHOLD = 0.40


def print_evaluation_table(metric):
    """Print the four outcomes for a selected evaluation metric."""

    outcomes = {
        "Caught a bad answer": [],
        "Passed a good answer": [],
        "Missed a bad answer": [],
        "Flagged a good answer": [],
    }

    for record in all_answers():
        answer_id = record["id"]
        human_label = labels[answer_id]

        if metric == "rules":
            automated_result = rule_check(
                record["question"],
                record["answer"]
            )

        else:
            automated_result = (
                similarity_score(
                    record["question"],
                    record["answer"]
                ) >= SIMILARITY_THRESHOLD
            )

        if not human_label and not automated_result:
            outcomes["Caught a bad answer"].append(answer_id)

        elif human_label and automated_result:
            outcomes["Passed a good answer"].append(answer_id)

        elif not human_label and automated_result:
            outcomes["Missed a bad answer"].append(answer_id)

        else:
            outcomes["Flagged a good answer"].append(answer_id)

    print(f"\n{metric.upper()} EVALUATION")

    for outcome, ids in outcomes.items():
        example = ids[0] if ids else "None"

        print(
            f"{outcome}: {len(ids)} | Example: {example}"
        )


def test_print_evaluation_results():
    print_evaluation_table("rules")
    print_evaluation_table("similarity")


# PART 3: Pass at k.
# Ask question 1 ten times.
# At least 8 answers must pass the rule-based check.

def test_question_one_pass_at_k():
    question = all_answers()[0]["question"]

    results = []

    for _ in range(10):
        response = ask(question)

        if isinstance(response, dict):
            answer = response["answer"]
        else:
            answer = response

        results.append(
            rule_check(question, answer)
        )

    passed = sum(results)

    print(
        f"\nQuestion 1 passed {passed}/10 times."
    )

    assert passed >= 8, (
        f"Pass-at-k failed: only {passed}/10 answers passed."
    )


# Allows running the evaluation tables directly.
if __name__ == "__main__":
    print_evaluation_table("rules")
    print_evaluation_table("similarity")

    print("\nSIMILARITY SCORES")

    for record in all_answers():
        score = similarity_score(
            record["question"],
            record["answer"]
        )

        print(f"{record['id']}: {score:.3f}")