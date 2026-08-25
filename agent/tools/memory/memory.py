import json
import os


class Memory:
    def __init__(self):
        self.file_path = os.path.join(os.path.dirname(__file__), "memory.json")

        if not os.path.exists(self.file_path):
            with open(self.file_path, "w", encoding="utf-8") as file:
                json.dump([], file)

    def save(self, information):
        with open(self.file_path, "r", encoding="utf-8") as file:
            memories = json.load(file)

        memories.append(information)

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(memories, file, indent=4, ensure_ascii=False)

    def get_all(self):
        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)