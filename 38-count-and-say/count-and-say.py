class Solution:
    def countAndSay(self, n: int) -> str:
        current = "1"

        for _ in range(1, n):
            parts = []
            i = 0
            length = len(current)

            while i < length:
                count = 1
                while i + count < length and current[i + count] == current[i]:
                    count += 1
                parts.append(f"{count}{current[i]}")
                i += count

            current = "".join(parts)

        return current 
        