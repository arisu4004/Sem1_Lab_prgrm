nums1=[2,4,6]
nums2=[1,3,5,8,13]
nums3=nums2
if all(x%2==0 for x in nums2):
    print(True)
elif all(x%2!=0 for x in nums2):
    print(True)
else:
    print(False)
    for i in range(len(nums2)):
        if nums2[i]%2!=0:
            nums3[i]=nums2[i]
        elif (nums2[i]-1)%2!=0:
            nums3[i]=nums2[i]-1
        else:
            for j in range(i+1,len(nums2)):
                if (nums2[i]-nums2[j])%2!=0:
                    nums3[i]=nums2[i]-nums2[j]

print(nums3)