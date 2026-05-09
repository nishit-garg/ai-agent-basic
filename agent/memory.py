from agent.constants import ROLE, CONTENT


class ConversationMemory:
    def __init__(self):
        self.history = []

    def add_message(self, role, content):
        self.history.append({ROLE: role, CONTENT: content})

    def get_history(self):
        return self.history