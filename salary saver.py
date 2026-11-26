# creating salary manager for saving salary for future
print("Hello user welcome to the salary saver our target is to save your salary for future")
name=input("So first tell me what is your name? ").upper()
print("So your name is",name)
# taking user salary and spending details
print("Now i will ask you what is your salary please dont enter in words enter in numbers")
Salary=int(input("So tell me what is your salary per month "))
print("So your salary per month is",Salary)
Salary_consumtion=['rents','food','house necceries','entertainment','if educations','others']
print("we spend most of the money on:",",".join(Salary_consumtion))
print("Now tell me how much you spend on rents per month")
Rents=int(input("So tell me how much you spend on rents per month "))
print("So you spend",Rents,"on rents per month")
food=int(input("So tell me how much you spend on food per month "))
print("So you spend",food,"on food per month")
house_necceries=int(input("So tell me how much you spend on house necceries per month "))
print("so you spend",house_necceries," on house necceries per month")
entertainment=int(input("So tell me how much you spend on entertainment per month "))
print("So you spend",entertainment,"on entertainment per month")
education=int(input("So tell me how much you spend on education per month "))
print("So you spend",education,"on education per month")
others=int(input("So tell me how much you spend on others per month "))
print("So you spend",others,"on others per month")
# total spending and balance calculation
total_spends=Rents+food+house_necceries+entertainment+education+others
balance=Salary-total_spends
print("Your remaining balance is",balance,"per month")
if balance>2000:
    print("ok you have good amount start investing this")
elif balance<=2000:
    print("alert you are running out of the money stop spending")
elif balance==0:
    print("warning you dont have money left")
    # creating loop for main system
while True:
 main_manu=input("""so here is the main system for your help
  1. check wallet status
  2. Add an expense
  3. deposite money
  4.shut down wallet
 hey user select what you want to see """)
 if main_manu=="1":
    print("opening wallet status please wait")
    print("here is the profile")
    profile={
  "name": name,
  "salary": Salary,
  "total spends": total_spends,
  "balance": balance}
    print(profile)
    main1=input("if you want to go to main manu enter 1 ")
    if main1=="1":
       print("ok going back")
       continue
    else:
       print("wrong input")
 elif main_manu=="2":
    print("opening page")
    main2=int(input("if there any othere expences enter here if not enter zero but in numbers only "))
    if int(main2)>0:
     total_spends=total_spends+main2
     balance=balance-main2
     print("your new balance is",balance)
    main1=input("if you want to go to main manu enter 1 ")
    if main1=="1":
     print("ok going back")
     continue
    else:
     print("wrong input")
 elif main_manu=="3":
    print("opening page")
    main3=int(input("if you have got any money from friends and from family and other ways enter the amount here if not enter zero but only in numbers "))
    if int(main3)>0:
     total_income=total_income+main3
     balance=balance+main3
     print("your new balance is",balance)
    main1=input("if you want to go to main manu enter 1 ")
    if main1=="1":
     print("ok going back")
     continue
    else:
     print("wrong input")
 elif main_manu=="4":
    print("shutting down wallet")
    break

   








