def understand_issue(user_input):
    text = user_input.lower()

    if "delay" in text or "late" in text:
        issue_type = "delivery_delay"
        time_delay = 120

    elif "payment" in text or "deducted" in text:
        issue_type = "payment_failed"
        time_delay = 0

    elif "wrong item" in text:
        issue_type = "wrong_item"
        time_delay = 0

    elif "cancel" in text:
        issue_type = "cancel_order"
        time_delay = 0

    elif "refund not received" in text:
        issue_type = "refund_issue"
        time_delay = 0

    elif "damaged" in text or "broken" in text:
        issue_type = "damaged_product"
        time_delay = 0

    elif "login" in text or "account" in text:
        issue_type = "account_issue"
        time_delay = 0

    else:
        issue_type = "unknown"
        time_delay = 0

    return {
        "issue_type": issue_type,
        "details": user_input,
        "time_delay": time_delay
    }