# Smart fit 


# Age 
# 1: ask for age
# 2: < 18 => Teenage Fitness Program. 
# 3: <= 40 => Regular Fitness Program.
# 4: else => Senior Wellness Program.

age = int(input("Please enter you age: "))

if age < 18: 
  print("Teenage Fitness Program.")
elif age <= 40:
  print("Regular Fitness Program.") 
else: 
  print("Senior Wellness Program.")


# Medical Condtion 
# 1: ask for medical condition => yes, no 
# 2: age >= 40 and has medical condtion => Medical Clearnace is required
# 3: age < 40 => Process Regeisteration
# 4: has not medical condtion => Process Regeisteration
# else => Invalid Input 

medical = input("Do you have medical conditions? (yes, no):"); 

if medical != "yes" or medical != "no": 
  print("Invalid Input Please Enter: (yes, no)")
elif medical == "yes" and age >= 40: 
  print("Medical Clearnace is required")
elif medical == "no" or age < 40 : 
  print("Process Regeisteration")
  

# > 40 yes => Medical Clearnace is required
# < 40 yes => Process Regeisteration
# > 40 no =>  Process Regeisteration
# < 40 no =>  Process Regeisteration



# membership 
# 1: ask for membership => Basic, Premium 
# 2: if Baisc
# - ask for personal training 
# if yes => Basic plan with personal training: 45$
# if no => Basic plan: 30$
# if Premium => Premium plan: 60$
# eles => Invalid Input

membership = input("Choose membership: (Basic: Permium): ")

if membership == "Basic": 
  personal_training = input("Do want personal training? (yes, no): ")

  if personal_training == "yes": 
    print("Basic plan with personal training: 45$")
  else: 
    print("Basic plan: 30$")
elif membership == "Premium": 
  print("Premium plan: 60$")
else: 
  print("Invalid Input Please Enter (Baisc or Premium)")



# discount 
# 1: member is Premium and age < 30 => discount 10% 
# 2: member is Premium and has medical condition => free consultation 
# 3: member is Basic and has no personal trainer => Recommend Upgrading to Premium

if membership == "Premium" and age < 30: 
  print("Discount 10%")

if membership == "Premium" and medical == "yes": 
  print("free consultation ")

if membership == "Basic" and personal_training == "no": 
  print("Recommend Upgrading to Premium")

