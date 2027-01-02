from collections import Counter

class Solution:
    def largestVariance(self, s: str) -> int:
        freq = Counter(s)
        max_variance = 0

        for major in freq:
            for minor in freq:

                if major == minor:
                    continue

                major_count = 0
                minor_count = 0
                remaining_minor = freq[minor]

                for ch in s:

                    if ch == major:
                        major_count += 1

                    if ch == minor:
                        minor_count += 1
                        remaining_minor -= 1

                    if minor_count > 0:
                        max_variance = max(
                            max_variance,
                            major_count - minor_count
                        )

                    if major_count < minor_count and remaining_minor > 0:
                        major_count = 0
                        minor_count = 0

        return max_variance
