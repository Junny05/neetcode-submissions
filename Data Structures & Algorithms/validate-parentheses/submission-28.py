class Solution:
    def isValid(self, s: str) -> bool:
        matching = {"}" : "{", "]" : "[", ")": "("}
        stack = []

        if len(s) == 1:
            return False

        for i in s:
            if i not in matching:
                stack.append(i)
            else:
                if not stack or stack.pop() != matching[i]:
                    return False
        return True if len(stack) == 0 else False


            