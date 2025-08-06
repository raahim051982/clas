print("enter marks obtained in 4 subjects: ")
math = int(input("math :"))
english = int(input("english :"))
algebra =int(input("algebra :"))
islamiat = int(input("islamiat :"))

sum = math+english+algebra+islamiat

print("sum of math,english,algebra,islamiat")

perc = (sum/300)*100

print(end="percantage mark = ")
print(perc)