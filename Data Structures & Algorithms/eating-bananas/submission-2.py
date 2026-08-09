class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r=1, max(piles) ## max speed always works; fallback
        res=r

        while l<=r:
            mid=(l+r)//2
            totalhours=0
            for pile in piles:
                totalhours+=math.ceil(pile/mid)
            if totalhours<=h: ## mid is fast enough 
                res=mid   ##record it, try something slower
                r=mid-1
            else:
                l=mid+1
        return res