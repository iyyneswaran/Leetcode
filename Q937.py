class Solution:
    def get_key(self, log: str):
        identifier, content = log.split(" ", 1)

        if content[0].isalpha():
            return (0, content, identifier)

        return (1,)

    def reorderLogFiles(self, logs: list[str]) -> list[str]:
        return sorted(logs, key=self.get_key)