class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        # Map each 'old' char to the set of 'new' chars it can become in one step
        allowed = {}
        for old, new in mappings:
            if old not in allowed:
                allowed[old] = set()
            allowed[old].add(new)

        # Check every possible window of length m in s
        for start in range(n - m + 1):
            matched = True
            for j in range(m):
                c_sub = sub[j]
                c_s = s[start + j]
                if c_sub != c_s and c_s not in allowed.get(c_sub, ()):
                    matched = False
                    break
            if matched:
                return True

        return False