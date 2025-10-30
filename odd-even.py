num=[2,3,4,5,6,7,8,9,10]
e=sum(n%2==0 for n in sum)
0=sum(n%2 for n in sum)
p=sum(all(n%i for i in range(2,n)) for n in nums if n>1)
print(f"Even:{e},Odd:{o}Prime:{p}")
