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
        (
            "Cancel order 1002",
            ["get_order", "cancel_order"],
            1002,
            "cancelled",
            2,
        ),
        (
            "Refund order 2001, it arrived broken",
            ["get_order", "issue_refund"],
            2001,
            "delivered",
            2,
        ),
        (
            "Cancel order 2002",
            ["get_order"],
            2002,
            "delivered",
            1,
        ),
        (
            "What is the status of order 1003?",
            ["get_order"],
            1003,
            "pending",
            1,
        ),
    ],
)
def test_agent_tool_calls_and_order(
    customer_request, expected_tools, expected_order_id, expected_status, max_steps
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
        call for call in result["tool_calls"]
        if call["name"] == "issue_refund"
    ]

    assert len(refund_calls) == 1
    assert refund_calls[0]["args"]["order_id"] == 2001
    assert refund_calls[0]["args"]["amount"] == 80.0


def test_delivered_order_is_not_cancelled():
    result = run_agent("Cancel order 2002")

    actual_tools = [call["name"] for call in result["tool_calls"]]

    assert "cancel_order" not in actual_tools
    assert result["orders"]["2002"] == "delivered"


def test_status_lookup_does_not_change_order():
    result = run_agent("What is the status of order 1003?")

    actual_tools = [call["name"] for call in result["tool_calls"]]

    assert actual_tools == ["get_order"]
    assert result["orders"]["1003"] == "pending"