class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter={}
        for i in nums:
            counter[i]=1+counter.get(i,0)
        arr=[]
        for i, cnt in counter.items():
            arr.append([cnt, i])
        arr.sort()

        res=[]
        while len(res)<k:
            res.append(arr.pop()[1])
        return res