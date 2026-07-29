class Solution: 
    def trap(self, height: List[int]) -> int: 
        if not height: 
            return 0 
         
        l,r= 0, len(height)-1 
        leftwall, rightwall=height[l], height[r] 
        res=0 
        while l<r: 
            if leftwall < rightwall: 
                l+=1 
                leftwall=max(leftwall, height[l]) 
                res+=leftwall-height[l] ##max wall on that side - height at that position 
            else: 
                r-=1 
                rightwall=max(rightwall, height[r]) 
                res+=rightwall-height[r] 
        return res