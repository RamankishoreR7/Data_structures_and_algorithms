"""def two_sum():
    nums=[1,2,3,4,5,6,7,8,9,10]
    target=18
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
                return i,j
    return False
print(two_sum())"""
def two_sum():
    nums=[1,2,3,4,5,6,7,8,9,10]
    target=18
    seen={}
    for i,num in enumerate(nums):
        needed=target-num
        if needed in seen:
            return i,seen[needed]
        seen[num]=i

    return False
print(two_sum())