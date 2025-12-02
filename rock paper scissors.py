import random   #برای گرفتن انتخاب تصادفی از کامپیوتر
user_score=0   #امتیاز کاربر
pc_score=0    #امتیاز سیستم

#-------------------step1-----------------------------
option=['r','p','s']   #تعریف آپشن های بازی
#-------------------step2-----------------------------
while True:

    print('r:rock, p:paper, s:scissors') 
    user_choice=input('Please enter one of above: \n').lower().strip()   #گرفتن خروجی از کاربر
    if user_choice not in option:    #اگه ورودی کاربر توی لیست نبود پیام مخصوص نشون بده
        print('Invalide choise!pleas try again.')
        continue
    #------------------step3------------------------------
    pc_choice=random.choice(option)   #انتخاب تصادفی در لیستی که بهش دادیم
    print(f'pc choice: {pc_choice}')

    #  تعریف شروط بازی-----------------step4------------------------------ 
    if user_choice==pc_choice:
        print('Equal.please try again.')
    elif user_choice=='r':
        if pc_choice=='p':
            pc_score+=1
            print('You lost.')  
        else: 
            user_score+=1     
            print('You win.')
    elif user_choice=='p':
        if pc_choice=='s':
            pc_score+=1
            print('You lost.')
        else:
            user_score+=1 
            print('You win.')    
    elif user_choice=='s':
        if pc_choice=='r':
            pc_score+=1
            print('You lost.')
        else:
            user_score+=1 
            print('You win.')   
    print(f'user:{user_score} - pc:{pc_score}.Lets go to the next hand') 
    print('------------------------------')       
    if pc_score==3 or user_score==3:   #شرط تموم شدن بازی(مثلا اینجا عدد 3 رو قرار دادیم).
        if user_score==3:
            print('You win finally.')
        else:
            print('You lost finally.')    
        break                 
    
        