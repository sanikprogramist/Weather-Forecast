import json
import random as r
from tkinter import *
import tkinter
from PIL import ImageTk, Image

root = Tk()
root.geometry("820x500")
root.iconphoto(False, tkinter.PhotoImage(file='w_icon.png'))
root.title('Weather Prediction Task')

deck = [1,1,1,1,1,1,2,3,4,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4]
total_number_cards = len(deck)
card=0
draw_allow = True
trial_complete = False
allow_choice = False
correct_counter = 0

jsonlist = open("results.json","r")
jsoncontent = jsonlist.read()
result_list = json.loads(jsoncontent)
print(result_list,"hello")

#1 = sun, 0 = rain
choice = 1
sun_probabilities = {1:0.75,2:0.57,3:0.43,4:0.25}
correct = 0
text = Label(root, text="You must predict the weather before drawing another card")
text_correct = Label(root, text="")
textrain = Label(root, text="")
textsun = Label(root, text="")
text_trial = Label(root, text=("Trial Number: "+str(len(result_list)+1)))
text_trial.config(font=("Courier bold", 8))
text_trial.grid(row=0,column=0, sticky=NW)
card_text = Label(root, text="Cards left: "+str(len(deck)))
card_text.config(font=("Courier bold", 8))
card_text.grid(row=1,column=0, sticky=NW)

atext = Label(root, text="").grid(row=1,column=0)
btext = Label(root, text="").grid(row=1,column=3)

white = Image.open("white.png")
resized_white = white.resize((300,400))
final_white = ImageTk.PhotoImage(resized_white)
white_display = Label(image=final_white).grid(row=2,column=1)

rain = PhotoImage(file="rain.png")
res_rain = rain.subsample(3,3)

sun = PhotoImage(file="sun.png")
res_sun = sun.subsample(8,8)

def reset_results():
    global result_list,deck, correct_counter, text, trial_complete, textrain, textsun, draw_allow,text_correct,img_display, card_text
    result_list=[]
    jsonlist = json.dumps(result_list)
    jsonfile = open("results.json","w")
    jsonfile.write(jsonlist)
    jsonfile.close()
    deck = [1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,1,2,3,4]
    card_text = Label(root, text="Cards left: "+str(len(deck)))
    card_text.config(font=("Courier bold", 8))
    card_text.grid(row=1,column=0, sticky=NW)
    correct_counter=0
    text.destroy()
    text = Label(root, text="You must predict the weather before drawing another card")
    trial_complete = False
    textrain.destroy()
    textsun.destroy()
    text_correct.destroy()
    draw_allow=True
    white_display = Label(image=final_white).grid(row=2,column=1)
    text_trial = Label(root, text=("Trial Number: "+str(len(result_list)+1)))
    text_trial.config(font=("Courier bold", 8))
    text_trial.grid(row=0,column=0,sticky=NW)
    
def display_card(card):
    global final_img,img_display
    picture_name = str(card)+".png"
    my_img = Image.open(picture_name)
    resized_img = my_img.resize((300, 400))
    final_img = ImageTk.PhotoImage(resized_img)
    img_display = Label(image=final_img).grid(row=2,column=1)
    
def draw_from_deck(event):
    global deck,draw_allow,text,space_text,card,text_correct,textrain,textsun,allow_choice,card_text
    if draw_allow==True:
        card = r.choice(deck)
        deck.remove(card)
        card_text = Label(root, text="Cards left: "+str(len(deck)))
        card_text.config(font=("Courier bold", 8))
        card_text.grid(row=1,column=0, sticky=NW)
        display_card(card)
        rainbutton['state'] = 'normal'
        sunbutton["state"] = 'normal'
        allow_choice=True
        draw_allow=False
        space_text.config(font=(14),fg="grey")
        text_correct.destroy()
        textsun.destroy()
        textrain.destroy()
    else:
        if trial_complete == False:
            text.grid(row=3,column=0,columnspan=3)

def choice_sun():
    global choice,textsun
    textsun = Label(root, text = "You chose Sun")
    textsun.config(font=("Courier bold", 15))
    textsun.grid(row=3,column=0)
    choice = 1

def choice_rain():
    global choice,textrain
    textrain = Label(root, text = "You chose Rain")
    textrain.config(font=("Courier bold", 14))
    textrain.grid(row=3,column=0)
    choice = 0

def choice_sun_key(event):
    global choice,textsun
    if allow_choice == True:
        textsun = Label(root, text = "You chose Sun")
        textsun.config(font=("Courier bold", 15))
        textsun.grid(row=3,column=0)
        choice = 1 

def choice_rain_key(event):
    global choice,textrain
    if allow_choice == True:
        textrain = Label(root, text = "You chose Rain")
        textrain.config(font=("Courier bold", 14))
        textrain.grid(row=3,column=0)
        choice = 0

def post_choice_stuff():
    global draw_allow,text,trial_complete, allow_choice
    rainbutton["state"] = "disabled"
    sunbutton["state"] = "disabled"
    allow_choice = False
    space_text.config(font=("Courier bold", 16),fg="black")
    text.destroy()
    if len(deck)>=1:
        draw_allow=True
        text = Label(root, text="You must predict the weather before drawing another card")
    else:
        trial_complete = True
        text = Label(root, text="Trial complete! Press enter to begin the next trial")
        text.config(font=("Courier bold", 20), fg="red")
        text.grid(row=0,column=0,columnspan=3,rowspan=2)

def post_choice_stuff_key(event):
    global draw_allow,text,trial_complete, allow_choice, trial_complete_key_switch
    if allow_choice == True:
        rainbutton["state"] = "disabled"
        sunbutton["state"] = "disabled"
        space_text.config(font=("Courier bold", 16),fg="black")
        text.destroy()
        if len(deck)>=1:
            draw_allow=True
            text = Label(root, text="You must predict the weather before drawing another card")
        else:
            trial_complete = True
            trial_complete_key_switch = True
            text = Label(root, text="Trial complete! Press enter to begin the next trial")
            text.config(font=("Courier bold", 20), fg="red")
            text.grid(row=0,column=0,columnspan=3,rowspan=2)

def right_wrong():
    global correct,text_correct, correct_counter
    sun_prob = sun_probabilities[card]
    prob = r.random()
    weather = [0,1][prob<=sun_prob]
    if weather == choice:
        correct = True
        text_correct = Label(root, text="CORRECT")
        text_correct.config(font=("Courier bold", 20),fg="green")
        correct_counter+=1
    else:
        correct = False
        text_correct = Label(root, text="INCORRECT")
        text_correct.config(font=("Courier bold",20),fg="red")
    text_correct.grid(row=3,column=2)

def right_wrong_key(event):
    global correct,text_correct, correct_counter, allow_choice
    if allow_choice==True:
        allow_choice = False
        sun_prob = sun_probabilities[card]
        prob = r.random()
        weather = [0,1][prob<=sun_prob]
        if weather == choice:
            correct = True
            text_correct = Label(root, text="CORRECT")
            text_correct.config(font=("Courier bold", 20),fg="green")
            correct_counter+=1
        else:
            correct = False
            text_correct = Label(root, text="INCORRECT")
            text_correct.config(font=("Courier bold",20),fg="red")
        text_correct.grid(row=3,column=2)

def end_of_trial():
    if trial_complete==True:
        proportion = correct_counter/total_number_cards
        result_list.append(proportion)
        jsonlist = json.dumps(result_list)
        jsonfile = open("results.json","w")
        jsonfile.write(jsonlist)
        jsonfile.close()
        
trial_complete_key_switch = True
def end_of_trial_key(event):
    global trial_complete_key_switch
    if (trial_complete==True and trial_complete_key_switch==True):
        print("dumped json key")
        proportion = correct_counter/total_number_cards
        result_list.append(proportion)
        jsonlist = json.dumps(result_list)
        jsonfile = open("results.json","w")
        jsonfile.write(jsonlist)
        jsonfile.close()
        trial_complete_key_switch = False

def reset(event):
    global deck, correct_counter, text, trial_complete, textrain, textsun, draw_allow,text_correct,img_display,card_text
    if trial_complete==True:
        deck = [1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,1,2,3,4]
        card_text = Label(root, text="Cards left: "+str(len(deck)))
        card_text.config(font=("Courier bold", 8))
        card_text.grid(row=1,column=0, sticky=NW)
        correct_counter=0
        text.destroy()
        text = Label(root, text="You must predict the weather before drawing another card")
        trial_complete = False
        textrain.destroy()
        textsun.destroy()
        text_correct.destroy()
        draw_allow=True
        white_display = Label(image=final_white).grid(row=2,column=1)
        text_trial = Label(root, text=("Trial Number: "+str(len(result_list)+1)))
        text_trial.config(font=("Courier bold", 8))
        text_trial.grid(row=0,column=0,sticky=NW)
    
space_text = Label(root, text="Press Space to draw new card")
space_text.config(font=("Courier bold", 16))
space_text.grid(row=0,column=1,rowspan=2)

root.bind("<space>",draw_from_deck)
root.bind("<Return>",reset)
root.bind("<Left>",choice_sun_key, add="+")
root.bind("<Left>",post_choice_stuff_key, add="+")
root.bind("<Left>",right_wrong_key, add="+")
root.bind("<Left>",end_of_trial_key, add="+")

root.bind("<Right>",choice_rain_key, add="+")
root.bind("<Right>",post_choice_stuff_key, add="+")
root.bind("<Right>",right_wrong_key, add="+")
root.bind("<Right>",end_of_trial_key, add="+")

sunbutton = Button(root, text="<-- SUN (or press the left key)",image=res_sun, compound=TOP,
                   command = lambda:[choice_rain(),post_choice_stuff(),right_wrong(),end_of_trial()],
                   width=250,height=350,bg="light goldenrod",state="disabled")
sunbutton.grid(row=2,column=0)
rainbutton = Button(root, text="(or press the right key) RAIN -->",image=res_rain,compound=TOP,
                    command = lambda:[choice_rain(),post_choice_stuff(),right_wrong(),end_of_trial()],
                    width=250,height=350,bg="light sky blue",state="disabled")
rainbutton.grid(row=2,column=2)
erase_databutton = Button(root, text="Erase all data",command=reset_results,width=10,height=1,bg="red")
erase_databutton.grid(row=1,column=2,sticky=NE)

root.mainloop()
