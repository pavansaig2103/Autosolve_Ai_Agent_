def validate_output(output, data):
    if not data["details"]:
        return "Error: Missing issue details. Please provide more information."

    if len(output.strip()) < 20:
        return "Error: Output too weak. Retrying..."

    return output