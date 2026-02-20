def financialGrowth(growthPercentage):

    left = 0
    right = len(growthPercentage) - 1
    endPointer = len(growthPercentage) - 1

    newArray = [0] * len(growthPercentage)

    while left <= right:
        if abs(growthPercentage[left]) > abs(growthPercentage[right]):
            newArray[endPointer] = growthPercentage[left] ** 2
            
            left += 1
        else:
            abs(growthPercentage[right]) > abs(growthPercentage[left])
            newArray[endPointer] = growthPercentage[right] ** 2
            
            right -= 1
        endPointer -= 1

    return newArray


if __name__== "__main__":
    testArray = [-8,-3,2,4,10]
    newArry = financialGrowth(testArray)
    print(newArry)