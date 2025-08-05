print("Enter your obtained marks in subject ")
a=int(input("Enter your marks in Hindi :"))
b=int(input("Enter your marks in English :"))
c=int(input("Enter your marks in Mathematics :"))
d=int(input("Enter your marks in Science :"))
e=int(input("Enter your marks in Social Science :"))
f=int(input("Enter your marks in Sanskrit :"))
Total=(a+b+c+d+e+f)
g=(Total/600)*100
print("Here is your percentage",g)
if(g>80 and g<100):
    print("Congrats you got A grade in exam ")
elif(g>50 and g<80):
    print("Work needed you got B grade in exam ")
elif(g>30 and g<50):
    print("Work hard you got C grade in exam ")
else:
    print("You got D grade in exam ")