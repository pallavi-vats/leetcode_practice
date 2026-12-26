from collections import Counter
from typing import List

class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:

        word_len = len(words[0])
        word_count = len(words)

        required = Counter(words)
        result = []

        for i in range(word_len):
            left = i
            window = Counter()
            count = 0

            for right in range(i, len(s) - word_len + 1, word_len):

                word = s[right:right + word_len]

                if word not in required:
                    window.clear()
                    count = 0
                    left = right + word_len
                    continue

                window[word] += 1
                count += 1

                while window[word] > required[word]:
                    left_word = s[left:left + word_len]
                    window[left_word] -= 1
                    left += word_len
                    count -= 1

                if count == word_count:
                    result.append(left)

        return result