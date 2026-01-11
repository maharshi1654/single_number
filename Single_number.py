nums=[2,2,1,4]
sol=0
for i in range(len(nums)):
    sol=sol^nums[i]
print(sol)