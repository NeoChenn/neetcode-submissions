class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        """
        backtracking:
        if len(attempt) == len(s) and attempt == s return True
        backtrack if len(attempt) >= len(s) 
        """
        string = list(s)
        failed = set()
        attempt = []

        def bt():
            if len(attempt) == len(string) and attempt == string:
                return True
            if len(attempt) in failed or len(attempt) >= len(string):
                return False

            for word in wordDict:
                added = 0
                for ch in word:
                    if len(attempt) >= len(string) or ch != string[len(attempt)]:
                        break
                    attempt.append(ch)
                    added += 1
                else: #The else block runs only if the loop finished without a break.
                    if bt():
                        return True
                for _ in range(added):
                    attempt.pop()
            failed.add(len(attempt))
            return False

        return bt()