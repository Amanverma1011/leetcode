class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a, b = nums1, nums2
        if len(a) > len(b):
            a, b = b, a
        m, n = len(a), len(b)
        half = (m + n + 1) // 2
        lo, hi = 0, m
        while lo <= hi:
            i = (lo + hi) // 2
            j = half - i
            aL = a[i - 1] if i > 0 else float('-inf')
            aR = a[i] if i < m else float('inf')
            bL = b[j - 1] if j > 0 else float('-inf')
            bR = b[j] if j < n else float('inf')
            if aL <= bR and bL <= aR:
                if (m + n) % 2:
                    return float(max(aL, bL))
                return (max(aL, bL) + min(aR, bR)) / 2
            elif aL > bR:
                hi = i - 1
            else:
                lo = i + 1
