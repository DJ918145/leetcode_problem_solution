class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        current_state = 10
        alice = True
        while current_state >= 1:
            if n>=current_state:
                n -= current_state
                current_state -= 1
                alice = not alice
            else:
                break
        return not alice
        
        
        