class Solution:
    def canAliceWin(self, n: int) -> bool:
        alice=True
        stones=n
        remove=10
        while stones>=remove:
            stones-=remove
            remove-=1
            alice= not alice
        return not alice
        
        