# ADK agent definition
import random

class Agent:
    def __init__(self):
        self.moves = ["rock", "paper", "scissors", "bomb"]

    def get_move(self, state):
        return random.choice([move for move in self.moves if move != "bomb" or not state.agent_bomb_used])