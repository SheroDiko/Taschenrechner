print("1. taschenrechner öffnen") 
print ("2. teschenrchner beenden")
i = input("select 1 um taschenrechner zu anfangen und 2 zu beenden  " )


while i== "1"  :

    x = int(input("enter the first number "))
    operation = input("enter your operation ")
    y = int (input ("enter the second number "))
    if operation == "+" :

        result = x+y
    elif operation == "-" :
        result = x-y 
    elif operation == "*" :
        result = x*y 
    elif operation == "/" and y != 0 :
        result = x/y
    elif operation == "/" and y == 0 :
        result = "devision durch 0 ist nicht möglich"
    else :
        result = "ungültige Operation"


    print (result)

    i = input("möchtest du weiterrechnen oder beenden? 1/2 ")

