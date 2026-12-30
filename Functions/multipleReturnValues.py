import statistics # Use for statistics(mean,mod...etc)
def mean_Median_Mode(list1):
    return statistics.mean(list1),statistics.mode(list1),statistics.median(list1) #END OF FUNCTION
a,b,c = mean_Median_Mode([1,2,2,8,66,89,34,23,44])
print(f"{a},{b},{c}")

#Multiple return statement for a single value

def add(a,b):
    if a == 0 & b == 0:
        return "you have enter zero for both varibles"
    else:
        return a+b
print(add(0,0))    
print(add(5,7))