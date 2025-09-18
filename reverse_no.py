def reversse_no(n):
  
    reverse_no=0
    while n!=0:
        number=n%10
        n=n//10
        reverse_no=(reverse_no*10)+number
    return reverse_no
# you can reverse any no in the bracket given below
print(reversse_no(556756))
