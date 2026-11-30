def filter_even(nums):
    #Возвращает список чётных чисел#

    res = []
    for n in nums:
        if n % 2 == 0:
            res.append(n)
    return res
