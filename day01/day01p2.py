import sys

data = sys.stdin.read()
lines = data.splitlines()
nums = {} 
for i in lines: 
    nums[i] = nums.get(i, 0) + 1

sorted_nums = sorted(nums, key=nums.get, reverse=False)
print(int(sorted_nums[0])*int(sorted_nums[1])*int(sorted_nums[2]))
