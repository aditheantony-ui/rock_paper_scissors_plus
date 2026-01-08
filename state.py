# Game state model
class GameState:
    def __init__(self):
        self.user_wins = 0
        self.agent_wins = 0
        self.ties = 0
        self.round_count = 0
        self.user_bomb_used = False
        self.agent_bomb_used = False