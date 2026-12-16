from Stack.stack import Stack


class Solution:
    @staticmethod
    def has_balanced_brackets(string: str) -> bool:
        openings = {'(', '[', '{'}
        combos = {'()', '[]', '{}'}
        stack = Stack()

        for s in string:
            if s in openings:
                stack.push(s)
            else:
                if stack.size() > 0:
                    if f'{stack.pop()}{s}' not in combos:
                        return False
                else:
                    return False
        if stack.size() > 0:
            return False

        return True
