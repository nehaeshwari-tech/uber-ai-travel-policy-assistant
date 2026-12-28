class ConversationMemory:

    def __init__(self, max_turns=5):
        self.max_turns = max_turns
        self.histories = {}

    def get_history(self, session_id="default"):
        return self.histories.get(session_id, [])

    def add_turn(
        self,
        user_message,
        assistant_message,
        session_id="default"
    ):
        history = self.get_history(session_id)

        history.append({
            "role": "user",
            "content": user_message
        })

        history.append({
            "role": "assistant",
            "content": assistant_message
        })

        self.histories[session_id] = history[
            -(self.max_turns * 2):
        ]

    def clear_history(self, session_id="default"):
        self.histories.pop(session_id, None)