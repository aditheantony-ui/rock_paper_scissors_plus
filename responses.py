# User-facing messages

def get_response(winner):
    if winner == "user":
        return "You win!"
    elif winner == "agent":
        return "You lose!"
    elif winner == "tie":
        return "It's a tie!"