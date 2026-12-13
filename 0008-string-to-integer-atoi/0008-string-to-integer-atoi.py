
class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        sign = 1
        result = 0
        n = len(s)

        while i < n and s[i] == ' ':
            i += 1

        if i < n and s[i] in '+-':
            if s[i] == '-':
                sign = -1
            i += 1

        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')
            result = result * 10 + digit
            i += 1

        result *= sign

        return max(-2**31, min(result, 2**31 - 1))
