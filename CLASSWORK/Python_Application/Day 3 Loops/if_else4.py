Age = int(input("Enter your Age :"))

if((Age>=0) and (Age<=10)):
    print("Ticket Price : FREE")
elif((Age>=11) and (Age<=40)):
    print("Ticket Price : 1000")
elif((Age>=41) and (Age<=65)):
    print("Ticket Price : 700")
else:
    print("Ticket Price : 500")


    #and la dogi condition check kerta 
    #or la ek jari condition valid asle ter run hoele
    #else if manje python madhe elif bolta 