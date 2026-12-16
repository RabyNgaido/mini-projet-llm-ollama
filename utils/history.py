from dataclasses import dataclass, field


@dataclass
class ConversationHistory:
    system_prompt: str = "Tu es un assistant utile, précis et convivial."
    messages: list[dict[str, str]] = field(default_factory=list)

    def as_messages(self) -> list[dict[str, str]]:
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.messages)
        return messages

    def add(self, role: str, content: str) -> None:
        self.messages.append({"role": role, "content": content})

    def clear(self) -> None:
        self.messages.clear()

    def export_text(self) -> str:
        lines = ["Conversation"]
        for message in self.messages:
            role = "Utilisateur" if message["role"] == "user" else "Assistant"
            lines.append(f"{role}: {message['content']}")
        return "\n\n".join(lines)
