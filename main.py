class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
       
        fullList = sorted(nums1 + nums2)
        medianEven = len(fullList)/2
        medianOdd = round(len(fullList)/2)
        if len(fullList)%2 == 0:
            print(fullList[int(medianEven-1)] + fullList[int(medianEven)] / 2)
        else:
            print(fullList[int(medianOdd)])


Solution().findMedianSortedArrays([1, 2], [3, 4])

    #this is a weird one honestly. 
