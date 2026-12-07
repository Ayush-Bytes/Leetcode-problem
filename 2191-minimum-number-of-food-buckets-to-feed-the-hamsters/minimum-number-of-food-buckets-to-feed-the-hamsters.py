class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        last_bucket = -2  # Index of the most recently placed food bucket

        for i, ch in enumerate(hamsters):
            if ch == 'H':
                # Already fed by a bucket at i - 1
                if last_bucket == i - 1:
                    continue

                # Greedily place at i + 1 so it can also feed a hamster at i + 2
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    last_bucket = i + 1
                # Otherwise place at i - 1 if available
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    last_bucket = i - 1
                else:
                    return -1

        return buckets