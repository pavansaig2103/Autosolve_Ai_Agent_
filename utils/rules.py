def apply_rules(data):
    issue = data["issue_type"]
    delay = data["time_delay"]

    if issue == "delivery_delay" and delay > 60:
        return "refund"

    elif issue == "payment_failed":
        return "refund"

    elif issue == "wrong_item":
        return "replacement"

    elif issue == "cancel_order":
        return "cancel"

    elif issue == "refund_issue":
        return "escalate"

    elif issue == "damaged_product":
        return "replacement"

    elif issue == "account_issue":
        return "support"

    else:
        return "escalate"