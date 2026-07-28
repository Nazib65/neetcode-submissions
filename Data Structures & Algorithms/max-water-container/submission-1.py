class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res=0
        i, j=0, len(heights)-1

        while i<j:
            area=(j-i)* min(heights[i], heights[j]) 
            #width multiplied by shortest wall because the shortest wall holds the water it dosent spill
            res=max(res, area)

            if heights[i]<heights[j]: ## we move to the shorter wall
                i+=1
            else:
                j-=1
        return res
    