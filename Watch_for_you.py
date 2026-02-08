#Start asking
print ("Hello, let's start ")
#Ask the user
answer = (input("Do you want to know which watches you can have depending on your budget? "))
#Convert user answer to lowercase
answer = answer.lower()
#Remove spaces from user answer to avoid errors
answer = answer.strip()

#If the answer is not yes, sure or no, ask again
#The (not in) is to say that the loop won't stop until the answer is one of the possible ones.
while answer not in ["yes", "sure", "no"]:
    print ("Invalid answer ")
    answer = input("Please answer yes, sure or no. ")
    #Convert user answer to lowercase
    answer = answer.lower()
    #Remove spaces from user answer to avoid errors
    answer = answer.strip()

#If the answer is yes or sure, continue asking for the budget
#The "in" operator checks if the answer is within these possibilities
if answer in ["yes", "sure"]:
      #Using a True loop makes it repeat infinitely until the user gives the expected answer
      while True:
       '''If we used an int input because we want the answer to be a number, 
       the program would try to convert the answer directly to an int,
       and if the user enters a letter the program would crash. 
       Without it, we analyze the text before converting it to an int'''
       
       budget = input("How much money are you willing to use? ")
       
       '''Used to check if the budget answer contains a comma or a period for decimals'''
       
       if "," in budget or "." in budget:
           print ("No decimals please, use round numbers")
           #Skips the rest and restarts the while loop
           continue
       
       #Python will try to do what follows, because we want to convert the answer from str to int
       try:
           budget = int(budget)
           #It's the only way to exit a while True loop
           break
         #Every try must end with an except,
         #so if a problem occurs (ValueError) the program doesn't die,
         #sees what to execute next, and keeps working.
         #And being inside a while True, after the except the program starts over.
       except ValueError:
           print("Please enter a valid number without letters.")

      #Now the loop is closed and the budget definitely exists, so we put the ifs here:

      #If the budget is $300 or less, you have these options.
      if budget <= 300:
        print ("With that budget you have different choices, even some with sapphire crystal.")
        option = input("You have options like the Orient Kamasu Diver, for about $300. Do you prefer another one? ")
        if option in ["yes", "sure", "Yes", "Sure"]:
            print ("If you prefer one inspired by cars, choose the Pagani Design for $124")
        else:
            print ("Great, you've found your ideal watch")

      #If the budget is $600 or less, you have these options.
      elif budget <= 600:
        print ("With that budget you have different choices, with sapphire crystal and even more prestigious brands.")
        option_2 = input("You have options like the Tissot PRX Powermatic 80: The most popular 'retro' design right now. Do you prefer another one? ")
        if option_2 in ["yes", "sure", "Yes", "Sure"]:
            print ("Then you can choose the Certina DS Action Diver: A professional Swiss watch for a lifetime.")
        else:
            print ("Great, you've found your ideal watch")

      #If the budget is $1000 or less, you have these options.
      elif budget <= 1000:
        print ("With that budget you have different choices, with sapphire crystal and even more prestigious brands. And now, dream watches.")
        option_3 = input("You have options like the Christopher Ward C60: Luxury finishes that compete with $3000 brands. Do you prefer another one? ")
        if option_3 in ["yes", "sure", "Yes", "Sure"]:
            print ("Then you can choose the Seiko SPB143: A modern classic inspired by the first Seiko divers.")
        else:
            print ("Great, you've found your ideal watch")

else: 
    print("Understood. If you don't want to filter by price, I recommend checking YouTube channels like 'Teddy Baldassarre' to see aesthetics.")