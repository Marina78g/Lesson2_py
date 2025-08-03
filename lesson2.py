var1 = int(input("введите превое число -> "))
var2 = int(input("введите второе число -> "))


str = "Число:"
             
if (var1 > var2):
   
   print(f"число {var1} больше, чем {var2}")
elif (var1 < var2):
   print(f"число {var2} меньше, чем {var1}")
else:
    print("числа равны")