def generate_action(data, decision):
    if decision == "refund":
        return f"""
Subject: Request for Refund

Dear Support Team,
I faced this issue: {data['details']}.
Kindly process my refund.

Thank you.
"""

    elif decision == "replacement":
        return f"""
Subject: Request for Replacement

Dear Support Team,
I received a damaged/wrong item: {data['details']}.
Please arrange a replacement.

Thank you.
"""

    elif decision == "cancel":
        return f"""
Subject: Request to Cancel Order

Dear Support Team,
I would like to cancel my order: {data['details']}.
Please process the cancellation.

Thank you.
"""

    elif decision == "support":
        return f"""
Subject: Account Issue Support

Dear Support Team,
I am facing an account issue: {data['details']}.
Please assist me.

Thank you.
"""

    else:
        return f"""
Subject: Issue Escalation

Dear Support Team,
I am facing this issue: {data['details']}.
Kindly look into it.

Thank you.
"""