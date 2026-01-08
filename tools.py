from google.adk import Tool

@Tool
def validate_move(user_input, state):
    valid_moves = ["rock", "paper", "scissors"]
    if not state.user_bomb_used:
        valid_moves.append("bomb")

    if user_input not in valid_moves:
        return {"valid": False, "message": "Invalid move. Round wasted."}

    return {"valid": True, "message": "Valid move."}

@Tool
def resolve_round(user_input, agent_move, state):
    if user_input == "bomb" and agent_move != "bomb":
        state.user_bomb_used = True
        return {"winner": "user", "message": "You win the round with a bomb!"}
    elif agent_move == "bomb" and user_input != "bomb":
        state.agent_bomb_used = True
        return {"winner": "agent", "message": "Agent wins the round with a bomb!"}
    elif user_input == agent_move:
        return {"winner": "tie", "message": "It's a tie!"}
    elif (user_input == "rock" and agent_move == "scissors") or \
         (user_input == "scissors" and agent_move == "paper") or \
         (user_input == "paper" and agent_move == "rock"):
        return {"winner": "user", "message": "You win the round!"}
    else:
        return {"winner": "agent", "message": "Agent wins the round!"}

@Tool
def update_game_state(state, user_input, agent_move, winner):
    state.round_count += 1
    if winner == "user":
        state.user_wins += 1
    elif winner == "agent":
        state.agent_wins += 1