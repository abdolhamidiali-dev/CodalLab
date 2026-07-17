def parse_command(text):
    parts = text.split()

    if len(parts) != 3:
        return None

    return {
        "command": parts[0],
        "letter_code": parts[1],
        "symbol": parts[2]
    }