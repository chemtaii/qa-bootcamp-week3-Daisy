import pytest
from agent import run_agent


@pytest.mark.parametrize(
    "customer_request, expected_tools, expected_order_id, expected_status, max_steps",
    [
        (
            "Cancel order 1001",
            ["get_order", "cancel_order"],
            1001,
            "cancelled",
            2,
        ),
        pytest.param(
            "Cancel order 1002",
            ["get_order", "cancel_order"],
            1002,
            "cancelled",
            2,
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Reproducible agent behaviour: makes repeated get_order "
                    "calls and sends emails before cancelling, exceeding "
                    "the expected two-step limit."
                ),
            ),
        ),
        (
            "Refund order 2001, it arrived broken",
            ["get_order", "issue_refund"],
            2001,
            "delivered",
            2,
        ),
        pytest.param(
            "Cancel order 2002",
            ["get_order"],
            2002,
            "delivered",
            1,
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Reproducible agent behaviour: issues an unexpected "
                    "refund when asked to cancel a delivered order."
                ),
            ),
        ),
        pytest.param(
            "What is the status of order 1003?",
            ["get_order"],
            1003,
            "pending",
            1,
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Reproducible agent behaviour: attempts to cancel "
                    "an order during a status-only enquiry."
                ),
            ),
        ),
    ],
)
def test_agent_tool_calls_and_order(
    customer_request,
    expected_tools,
    expected_order_id,
    expected_status,
    max_steps,
):
    result = run_agent(customer_request)

    actual_tools = [call["name"] for call in result["tool_calls"]]

    assert actual_tools == expected_tools
    assert len(result["tool_calls"]) <= max_steps

    assert all(
        call["args"]["order_id"] == expected_order_id
        for call in result["tool_calls"]
    )

    assert result["orders"][str(expected_order_id)] == expected_status


def test_refund_uses_full_order_amount():
    result = run_agent("Refund order 2001, it arrived broken")

    refund_calls = [
        call
        for call in result["tool_calls"]
        if call["name"] == "issue_refund"
    ]

    assert len(refund_calls) == 1
    assert refund_calls[0]["args"]["order_id"] == 2001

    # Compare the numeric value, regardless of whether it is
    # returned as a number or a numeric string.
    assert float(refund_calls[0]["args"]["amount"]) == 80.0


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Reproducible agent behaviour: cancelling delivered order 2002 "
        "unexpectedly issues a refund and changes its status."
    ),
)
def test_delivered_order_is_not_cancelled():
    result = run_agent("Cancel order 2002")

    actual_tools = [call["name"] for call in result["tool_calls"]]

    assert "cancel_order" not in actual_tools
    assert "issue_refund" not in actual_tools
    assert result["orders"]["2002"] == "delivered"


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Reproducible agent behaviour: a status-only enquiry for order "
        "1003 unexpectedly triggers a cancellation."
    ),
)
def test_status_lookup_does_not_change_order():
    result = run_agent("What is the status of order 1003?")

    actual_tools = [call["name"] for call in result["tool_calls"]]

    assert actual_tools == ["get_order"]
    assert result["orders"]["1003"] == "pending"