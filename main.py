# Entry point for the Rock-Paper-Scissors Plus game
from google.adk import Agent as ADKAgent
from state import GameState
from tools import validate_move, resolve_round, update_game_state

def main():
    print("Welcome to Rock-Paper-Scissors Plus!")
    print("Rules: Best of 3 rounds. Valid moves: rock, paper, scissors, bomb (once per game). Bomb beats all.")

    agent = ADKAgent()
    state = GameState()

    while state.round_count < 3:
        print(f"\nRound {state.round_count + 1}")
        user_input = input("Your move: ")

        validation_result = validate_move(user_input, state)
        if not validation_result["valid"]:
            print(validation_result["message"])
            state.round_count += 1
            continue

        agent_move = agent.get_move(state)
        print(f"Agent chose: {agent_move}")

        round_result = resolve_round(user_input, agent_move, state)
        print(round_result["message"])

        update_game_state(state, user_input, agent_move, round_result["winner"])

    print("\nGame Over!")
    if state.user_wins > state.agent_wins:
        print("You win the game!")
    elif state.agent_wins > state.user_wins:
        print("Agent wins the game!")
    else:
        print("The game is a draw!")

if __name__ == "__main__":
    main()