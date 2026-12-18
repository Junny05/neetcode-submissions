class Solution:
    def isValid(self, s: str) -> bool:
        matching = {"}" : "{", "]" : "[", ")": "("}
        stack = []

        for i in s:
            if i not in matching:
                stack.append(i)
            else:
                if not stack or stack.pop() != matching[i]:
                    return False
        return True if len(stack) == 0 else False


            