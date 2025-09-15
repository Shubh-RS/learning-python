
def sum_n(n):
    
    if (n==0):
        return 0
    else:
        sum_d=sum_n(n-1)+n
    return sum_d
# print(sum_n(6))
# print(sum_n(1980))
print(sum_n(45))