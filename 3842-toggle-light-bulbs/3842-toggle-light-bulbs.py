class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        stack = []
        for i in bulbs:
            if i not in stack:
                stack.append(i)
            else:
                stack.remove(i)
        return sorted(stack)