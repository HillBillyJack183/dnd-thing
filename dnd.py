import tkinter as tk
import tkinter.messagebox, random, json, os, fitz
from tkinter import Tk, Canvas,Frame, Scrollbar, Label, BOTH, LEFT, RIGHT, Y
from tkinter import font as tkFont
from tkinter.constants import SUNKEN
from PIL import Image

first =tk.Tk()
first.title("DND Helper")
first.geometry("450x600")
icon_image = tk.PhotoImage(file='icon.png')
first.wm_iconphoto(True, icon_image)
first.resizable(False, False)

def open_player(): 
    main = tk.Toplevel(first)
    main.title("Player")
    main.geometry("570x600")
    main.resizable(False, False)

    def open_roller():
        roller = tk.Toplevel(main)
        roller.title("Dice Roller")
        roller.geometry("640x500") 
        roller.resizable(False, False)

        history2 = tk.Text(roller, width=10, height=10)
        history2.place(x=0, y=90)
        history4 = tk.Text(roller, width=10, height=10)
        history4.place(x=80, y=90)
        history6 = tk.Text(roller, width=10, height=10)
        history6.place(x=160, y=90)
        history8 = tk.Text(roller, width=10, height=10)
        history8.place(x=240, y=90)
        history10 = tk.Text(roller, width=10, height=10)
        history10.place(x=320, y=90)
        history12 = tk.Text(roller, width=10, height=10)
        history12.place(x=400, y=90)
        history20 = tk.Text(roller, width=10, height=10)
        history20.place(x=480, y=90)
        history100 = tk.Text(roller, width=10, height=10)
        history100.place(x=560, y=90)

        def roll_die2():
            result2 = random.randint(1, 2)
            history2.insert(tk.END, f"{result2}\n")
            history2.see(tk.END)
        def roll_die4():
            result4 = random.randint(1, 4)
            history4.insert(tk.END, f"{result4}\n")
            history4.see(tk.END)
        def roll_die6():
            result6 = random.randint(1, 6)
            history6.insert(tk.END, f"{result6}\n")
            history6.see(tk.END)
        def roll_die8():
            result8 = random.randint(1, 8)
            history8.insert(tk.END, f"{result8}\n")
            history8.see(tk.END)
        def roll_die10():
            result10 = random.randint(1, 10)
            history10.insert(tk.END, f"{result10}\n")
            history10.see(tk.END)
        def roll_die12():
            result12 = random.randint(1, 12)
            history12.insert(tk.END, f"{result12}\n")
            history12.see(tk.END)
        def roll_die20():
            result20 = random.randint(1, 20)
            history20.insert(tk.END, f"{result20}\n")
            history20.see(tk.END)
        def roll_die100():
            result100 = random.randint(1, 100)
            history100.insert(tk.END, f"{result100}\n")
            history100.see(tk.END)

        def clear_history2():
            history2.delete("1.0", tk.END)
        def clear_history4():
            history4.delete("1.0", tk.END)
        def clear_history6():
            history6.delete("1.0", tk.END)
        def clear_history8():
            history8.delete("1.0", tk.END)
        def clear_history10():
            history10.delete("1.0", tk.END)
        def clear_history12():
            history12.delete("1.0", tk.END)
        def clear_history20():
            history20.delete("1.0", tk.END)
        def clear_history100():
            history100.delete("1.0", tk.END)

        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history2).place(x=0, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history4).place(x=80, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history6).place(x=160, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history8).place(x=240, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history10).place(x=320, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history12).place(x=400, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history20).place(x=480, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history100).place(x=560, y=240)

        roll2 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die2)
        roll2.place(x=0, y=25)
        roll4 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die4)
        roll4.place(x=80, y=25)
        roll6 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die6)
        roll6.place(x=160, y=25)
        roll8 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die8)
        roll8.place(x=240, y=25)
        roll10 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die10)
        roll10.place(x=320, y=25)
        roll12 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die12)
        roll12.place(x=400, y=25)
        roll20 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die20)
        roll20.place(x=480, y=25)
        roll100 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die100)
        roll100.place(x=560, y=25)

        text2 = tk.Text(roller, width=80, height=1)
        text2.insert(tk.END, " 2 SIDES   4 SIDES   6 SIDES   8 SIDES   10 SIDES  12 SIDES  20 SIDES 100 SIDES")
        text2.place(x=0, y=5)
        text2.config(state=tk.DISABLED)
    def open_notes():
        notepad = tk.Toplevel(main)
        notepad.title("Notepad")
        notepad.geometry("640x500")
        notepad.resizable(False, False)
        notes_file = "notes_player"

        def save_notes():
            with open(notes_file, "w", encoding="utf-8") as f:
                f.write(text_box.get("1.0", tk.END))
        
        def on_close():
            save_notes()
            notepad.destroy()
        
        text_box = tk.Text(notepad, wrap=tk.WORD)
        text_box.pack(expand=True, fill=tk.BOTH)
        
        if os.path.exists(notes_file):
            with open(notes_file, "r", encoding="utf-8") as f:
                text_box.insert(tk.END, f.read())
        
        save_btn = tk.Button(notepad, text="Save", bg="lightgreen", command=save_notes)
        save_btn.pack(side=tk.BOTTOM, fill=tk.X)
        notepad.protocol("WM_DELETE_WINDOW", on_close)
    def open_calc():
        calc = tk.Toplevel(main) 
        calc.title("Calculator")

        frame = tk.Frame(calc, bg="skyblue", padx=10)
        frame.pack()

        entry = tk.Entry(frame, relief=SUNKEN, borderwidth=3, width=30)
        entry.grid(row=0, column=0, columnspan=3, ipady=2, pady=2)

        def click(num):
            entry.insert(tk.END, num)

        def equal():
            try:
                res = str(eval(entry.get()))
                entry.delete(0, tk.END)
                entry.insert(0, res)
            except:
                tk.messagebox.showinfo("Error", "Syntax Error")

        def clear():
            entry.delete(0, tk.END)

        buttons = [
            ('1', 1, 0), ('2', 1, 1), ('3', 1, 2),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2),
            ('7', 3, 0), ('8', 3, 1), ('9', 3, 2),
            ('0', 4, 1), ('+', 5, 0), ('-', 5, 1),
            ('*', 5, 2), ('/', 6, 0)
        ]

        for txt, r, c in buttons:
            tk.Button(frame, text=txt, padx=15, pady=5, width=3, command=lambda t=txt: click(t)).grid(row=r, column=c, pady=2)

        tk.Button(frame, text="Clear", padx=15, pady=5, width=12, command=clear).grid(row=6, column=1, columnspan=2, pady=2)
        tk.Button(calc, text="=", padx=15, pady=5, width=9, command=equal).grid(row=7, column=0, columnspan=3, pady=2)
    def open_paint():
        paint_window = tk.Toplevel(main)
        paint_window.title("Paint")
        paint_window.geometry("1000x750")

        canvas = tk.Canvas(paint_window, width=800, height=650, bg="white")
        canvas.pack(pady=10)

        tk.Label(paint_window, text="Hold and drag left mouse button to draw.").pack()

        drawing_data = []

        def draw(event):
            x1, y1 = (event.x - 3), (event.y - 3)
            x2, y2 = (event.x + 3), (event.y + 3)
            colour = "#000000"
            canvas.create_line(x1, y1, x2, y2, fill=colour, width=2)
            drawing_data.append({
                "x1": x1, "y1": y1,
                "x2": x2, "y2": y2,
                "color": colour
            })

        def save_to_json():
            with open("drawing_player.json", "w") as f:
                json.dump(drawing_data, f)
            print("Drawing saved to drawing_DM.json")

        def load_from_json():
            nonlocal drawing_data  # <- ensures we modify the local list
            try:
                with open("drawing_player.json", "r") as f:
                    loaded_data = json.load(f)
                canvas.delete("all")  # clear before loading
                for line in loaded_data:
                    canvas.create_line(
                        line["x1"], line["y1"],
                        line["x2"], line["y2"],
                        fill=line["color"], width=2
                    )
                drawing_data = loaded_data  # update the list
                print("Drawing loaded from drawing_player.json")
            except FileNotFoundError:
                print("No saved drawing found.")

        def clear_canvas():
            nonlocal drawing_data
            canvas.delete("all")
            drawing_data = []
            print("Canvas cleared.")

        canvas.bind("<B1-Motion>", draw)

        button_frame = tk.Frame(paint_window)
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="Save", command=save_to_json).pack(side="left", padx=5)
        tk.Button(button_frame, text="Load", command=load_from_json).pack(side="left", padx=5)
        tk.Button(button_frame, text="Clear", command=clear_canvas).pack(side="left", padx=5)

        load_from_json()  # automatically load on window open
    def open_charsheet():
        char = tk.Toplevel(main)
        char.title("Character Sheet")
        char.geometry("1200x800")
        char.resizable(False, False)


                #LABEL TEXT

        name1 = tk.Text(char, height=1, width=15)
        name1.insert(tk.END, "Character Name")
        name1.config(state="disabled")
        name1.place(x=0, y=0)

        class1 = tk.Text(char, height=1, width = 17)
        class1.insert(tk.END, " Class and Level ")
        class1.config(state="disabled")
        class1.place(x=150, y=30)

        back1 = tk.Text(char, height=1, width=17)
        back1.insert(tk.END, "    Background   ")
        back1.config(state="disabled")
        back1.place(x=150, y=52)

        player_name1 = tk.Text(char, height=1, width=17)
        player_name1.insert(tk.END, "  Player Name  ")
        player_name1.config(state="disabled")
        player_name1.place(x=150, y=74)

        race1= tk.Text(char, height=1, width=17)
        race1.insert(tk.END, "       Race      ")
        race1.config(state="disabled")
        race1.place(x=150, y=96)

        alignment1 = tk.Text(char, height=1, width=17)
        alignment1.insert(tk.END, "    Alignment    ")
        alignment1.config(state="disabled")
        alignment1.place(x=150, y=118)

        exp1 = tk.Text(char, height=1, width=17)
        exp1.insert(tk.END, "Experience Points")
        exp1.config(state="disabled")
        exp1.place(x=150, y=140)

        strength1 = tk.Text(char, height=1, width=12)
        strength1.insert(tk.END, "Strength")
        strength1.config(state="disabled")
        strength1.place(x=0, y=30)

        dexterity1 = tk.Text(char, height=1, width=12)
        dexterity1.insert(tk.END, "Dexterity")
        dexterity1.config(state="disabled")
        dexterity1.place(x=0, y=52)

        constitution1 = tk.Text(char, height=1, width=12)
        constitution1.insert(tk.END, "Constitution")
        constitution1.config(state="disabled")
        constitution1.place(x=0, y=74)

        intelligence1 = tk.Text(char, height=1, width=12)
        intelligence1.insert(tk.END, "Intelligence")
        intelligence1.config(state="disabled")
        intelligence1.place(x=0, y=96)

        wisdom1 = tk.Text(char, height=1, width=12)
        wisdom1.insert(tk.END, "Wisdom")
        wisdom1.config(state="disabled")
        wisdom1.place(x=0, y=118)

        charisma1 = tk.Text(char, height=1, width=12)
        charisma1.insert(tk.END, "Charisma")
        charisma1.config(state="disabled")
        charisma1.place(x=0, y=140)

        maxhp1 = tk.Text(char, height=1, width=12)
        maxhp1.insert(tk.END, " Maximum HP ")
        maxhp1.config(state="disabled")
        maxhp1.place(x=0, y=170)

        curhp1 = tk.Text(char, height=1, width=12)
        curhp1.insert(tk.END, " Current HP ")
        curhp1.config(state="disabled")
        curhp1.place(x=0, y=192)

        temphp1 = tk.Text(char, height=1, width=12)
        temphp1.insert(tk.END, "Temporary HP")
        temphp1.config(state="disabled")
        temphp1.place(x=0, y=214)

        inspiration1 = tk.Text(char,height=1, width=11)
        inspiration1.insert(tk.END, "Inspiration")
        inspiration1.config(state="disabled")
        inspiration1.place(x=150, y=170)

               #WRITABLE TEXT

        name2 = tk.Text(char, height=1, width=45)
        name2.insert(tk.END, "")
        name2.place(x=125, y=0)

        class2 = tk.Text(char, height=1, width=24)
        class2.insert(tk.END, "")
        class2.place(x=293, y=30)

        back2 = tk.Text(char, height=1, width=24)
        back2.insert(tk.END, "")
        back2.place(x=293, y=52)

        player_name2 = tk.Text(char, height=1, width=24)
        player_name2.insert(tk.END, "")
        player_name2.place(x=293, y=74)

        race2 = tk.Text(char, height=1, width=24)
        race2.insert(tk.END, "")
        race2.place(x=293, y=96)

        alignment2 = tk.Text(char, height=1, width=24)
        alignment2.insert(tk.END, "")
        alignment2.place(x=293, y=118)

        exp2 = tk.Text(char, height=1, width=24)
        exp2.insert(tk.END, "")
        exp2.place(x=293, y=140)

        strength2 = tk.Text(char, height=1, width=2)
        strength2.insert(tk.END, "")
        strength2.place(x=103, y=30)

        strength3 = tk.Text(char, height=1, width=2)
        strength3.insert(tk.END, "")
        strength3.place(x=123, y=30)

        dexterity2 = tk.Text(char, height=1, width=2)
        dexterity2.insert(tk.END, "")
        dexterity2.place(x=103, y=52)

        dexterity3 = tk.Text(char, height=1, width=2)
        dexterity3.insert(tk.END, "")
        dexterity3.place(x=123, y=52)

        constitution2 = tk.Text(char, height=1, width=2)
        constitution2.insert(tk.END, "")
        constitution2.place(x=103, y=74)

        constitution3 = tk.Text(char, height=1, width=2)
        constitution3.insert(tk.END, "")
        constitution3.place(x=123, y=74)

        intelligence2 = tk.Text(char, height=1, width=2)
        intelligence2.insert(tk.END, "")
        intelligence2.place(x=103, y=96)

        intelligence3 = tk.Text(char, height=1, width=2)
        intelligence3.insert(tk.END, "")
        intelligence3.place(x=123, y=96)

        wisdom2 = tk.Text(char, height=1, width=2)
        wisdom2.insert(tk.END, "")
        wisdom2.place(x=103, y=118)

        wisdom3 = tk.Text(char, height=1, width=2)
        wisdom3.insert(tk.END, "")
        wisdom3.place(x=123, y=118)

        charisma2 = tk.Text(char, height=1, width=2)
        charisma2.insert(tk.END, "")
        charisma2.place(x=103, y=140)

        charisma3 = tk.Text(char, height=1, width=2)
        charisma3.insert(tk.END, "")
        charisma3.place(x=123, y=140)

        maxhp2 = tk.Text(char, height=1, width=3)
        maxhp2.insert(tk.END, "")
        maxhp2.place(x=103, y=170)

        curhp2 = tk.Text(char, height=1, width=3)
        curhp2.insert(tk.END, "")
        curhp2.place(x=103, y=192)

        temphp2 = tk.Text(char, height=1, width=3)
        temphp2.insert(tk.END, "")
        temphp2.place(x=103, y=214)

        inspiration2 = tk.Text(char,height=1, width=2)
        inspiration2.insert(tk.END, "")
        inspiration2.place(x=244, y=170)


# this saves it dont fuck it up like a retard

        def save_character():
            data = {
                    "name": name2.get("1.0", "end-1c"),
                    "class": class2.get("1.0", "end-1c"),
                    "background": back2.get("1.0", "end-1c"),
                    "player_name": player_name2.get("1.0", "end-1c"),
                    "race": race2.get("1.0", "end-1c"),
                    "alignment": alignment2.get("1.0", "end-1c"),
                    "experience": exp2.get("1.0", "end-1c"),
                    "inspiration":inspiration2.get("1.0","end-1c"),

                    "strength": [strength2.get("1.0", "end-1c"), strength3.get("1.0", "end-1c")],
                    "dexterity": [dexterity2.get("1.0", "end-1c"), dexterity3.get("1.0", "end-1c")],
                    "constitution": [constitution2.get("1.0", "end-1c"), constitution3.get("1.0", "end-1c")],
                    "intelligence": [intelligence2.get("1.0", "end-1c"), intelligence3.get("1.0", "end-1c")],
                    "wisdom": [wisdom2.get("1.0", "end-1c"), wisdom3.get("1.0", "end-1c")],
                    "charisma": [charisma2.get("1.0", "end-1c"), charisma3.get("1.0", "end-1c")],
                    
                    "hp": {
                            "max": maxhp2.get("1.0", "end-1c"),
                            "current": curhp2.get("1.0", "end-1c"),
                            "temp": temphp2.get("1.0", "end-1c")
                            }
                    }

            with open("player_characters.json", "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False)
                f.write("\n")
            print("Character saved!")


        def load_character():

            # make sure this exist if not uh oh
            if not os.path.exists("playercharacters.json"):
                print("No saved characters found.")
                return

            with open("player_characters.json", "r", encoding="utf-8") as f:
                lines = f.readlines()

            if not lines:
                print("No characters in file.")
                return

            last_entry = json.loads(lines[-1])

            # wipe away the sins
            for widget in [
                name2, class2, back2, player_name2, race2, alignment2, exp2,
                strength2, strength3, dexterity2, dexterity3,
                constitution2, constitution3, intelligence2, intelligence3,
                wisdom2, wisdom3, charisma2, charisma3,
                maxhp2, curhp2, temphp2, inspiration2
            ]:
                widget.delete("1.0", "end")

            strength = last_entry.get("strength", ["", ""])
            dexterity = last_entry.get("dexterity", ["", ""])
            constitution = last_entry.get("constitution", ["", ""])
            intelligence = last_entry.get("intelligence", ["", ""])
            wisdom = last_entry.get("wisdom", ["", ""])
            charisma = last_entry.get("charisma", ["", ""])
            hp = last_entry.get("hp", {"max": "", "current": "", "temp": ""})

            # fill it up like a cheap whore
            name2.insert("1.0", last_entry.get("name", ""))
            class2.insert("1.0", last_entry.get("class", ""))
            back2.insert("1.0", last_entry.get("background", ""))
            player_name2.insert("1.0", last_entry.get("player_name", ""))
            race2.insert("1.0", last_entry.get("race", ""))
            alignment2.insert("1.0", last_entry.get("alignment", ""))
            exp2.insert("1.0", last_entry.get("experience", ""))
            inspiration2.insert("1.0", last_entry.get("inspiration", ""))

            strength2.insert("1.0", strength[0])
            strength3.insert("1.0", strength[1])
            dexterity2.insert("1.0", dexterity[0])
            dexterity3.insert("1.0", dexterity[1])
            constitution2.insert("1.0", constitution[0])
            constitution3.insert("1.0", constitution[1])
            intelligence2.insert("1.0", intelligence[0])
            intelligence3.insert("1.0", intelligence[1])
            wisdom2.insert("1.0", wisdom[0])
            wisdom3.insert("1.0", wisdom[1])
            charisma2.insert("1.0", charisma[0])
            charisma3.insert("1.0", charisma[1])

            maxhp2.insert("1.0", hp.get("max", ""))
            curhp2.insert("1.0", hp.get("current", ""))
            temphp2.insert("1.0", hp.get("temp", ""))

            print("Last character loaded!")


        save_button = tk.Button(char, text="Save", command=save_character)
        save_button.place(x=0, y=770)

        load_button = tk.Button(char, text="Load Last", command=load_character)
        load_button.place(x=50, y=770)



    roller_button = tk.Button(main, text="Dice Roller", bg="teal", width = 20, height=5, command=open_roller)
    roller_button.grid(row=0, column=0)
    notes_button = tk.Button(main, text='Notepad', bg='teal',width=20, height=5, command=open_notes)
    notes_button.grid(row=0, column=1)
    calc_button = tk.Button(main, text="Calculator", bg='teal', width= 20, height=5, command=open_calc,)
    calc_button.grid(row=0, column=2)
    paint_button = tk.Button(main, text="painter" ,bg='teal', width=20, height=5, command=open_paint)
    paint_button.grid(row=1, column=0)
    charsht_button = tk.Button(main, text="Character Sheet", bg="teal", width=20, height=5, command=open_charsheet)
    charsht_button.grid(row=1, column=1)

def open_master(): 
    main2 = tk.Toplevel(first)
    main2.title("Master")
    main2.geometry("570x600")
    main2.resizable(False, False)


    def open_roller():
        roller = tk.Toplevel(main2)
        roller.title("Dice Roller")
        roller.geometry("640x500") 
        roller.resizable(False, False)

        history2 = tk.Text(roller, width=10, height=10)
        history2.place(x=0, y=90)
        history4 = tk.Text(roller, width=10, height=10)
        history4.place(x=80, y=90)
        history6 = tk.Text(roller, width=10, height=10)
        history6.place(x=160, y=90)
        history8 = tk.Text(roller, width=10, height=10)
        history8.place(x=240, y=90)
        history10 = tk.Text(roller, width=10, height=10)
        history10.place(x=320, y=90)
        history12 = tk.Text(roller, width=10, height=10)
        history12.place(x=400, y=90)
        history20 = tk.Text(roller, width=10, height=10)
        history20.place(x=480, y=90)
        history100 = tk.Text(roller, width=10, height=10)
        history100.place(x=560, y=90)

        def roll_die2():
            result2 = random.randint(1, 2)
            history2.insert(tk.END, f"{result2}\n")
            history2.see(tk.END)
        def roll_die4():
            result4 = random.randint(1, 4)
            history4.insert(tk.END, f"{result4}\n")
            history4.see(tk.END)
        def roll_die6():
            result6 = random.randint(1, 6)
            history6.insert(tk.END, f"{result6}\n")
            history6.see(tk.END)
        def roll_die8():
            result8 = random.randint(1, 8)
            history8.insert(tk.END, f"{result8}\n")
            history8.see(tk.END)
        def roll_die10():
            result10 = random.randint(1, 10)
            history10.insert(tk.END, f"{result10}\n")
            history10.see(tk.END)
        def roll_die12():
            result12 = random.randint(1, 12)
            history12.insert(tk.END, f"{result12}\n")
            history12.see(tk.END)
        def roll_die20():
            result20 = random.randint(1, 20)
            history20.insert(tk.END, f"{result20}\n")
            history20.see(tk.END)
        def roll_die100():
            result100 = random.randint(1, 100)
            history100.insert(tk.END, f"{result100}\n")
            history100.see(tk.END)

        def clear_history2():
            history2.delete("1.0", tk.END)
        def clear_history4():
            history4.delete("1.0", tk.END)
        def clear_history6():
            history6.delete("1.0", tk.END)
        def clear_history8():
            history8.delete("1.0", tk.END)
        def clear_history10():
            history10.delete("1.0", tk.END)
        def clear_history12():
            history12.delete("1.0", tk.END)
        def clear_history20():
            history20.delete("1.0", tk.END)
        def clear_history100():
            history100.delete("1.0", tk.END)

        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history2).place(x=0, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history4).place(x=80, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history6).place(x=160, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history8).place(x=240, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history10).place(x=320, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history12).place(x=400, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history20).place(x=480, y=240)
        tk.Button(roller, text="Clear", bg="red", width=10, command=clear_history100).place(x=560, y=240)

        roll2 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die2)
        roll2.place(x=0, y=25)
        roll4 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die4)
        roll4.place(x=80, y=25)
        roll6 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die6)
        roll6.place(x=160, y=25)
        roll8 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die8)
        roll8.place(x=240, y=25)
        roll10 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die10)
        roll10.place(x=320, y=25)
        roll12 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die12)
        roll12.place(x=400, y=25)
        roll20 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die20)
        roll20.place(x=480, y=25)
        roll100 = tk.Button(roller, text="Roll", bg="teal", width = 10,command=roll_die100)
        roll100.place(x=560, y=25)

        text2 = tk.Text(roller, width=80, height=1)
        text2.insert(tk.END, " 2 SIDES   4 SIDES   6 SIDES   8 SIDES   10 SIDES  12 SIDES  20 SIDES 100 SIDES")
        text2.place(x=0, y=5)
        text2.config(state=tk.DISABLED)

    def open_notes():
        notepad = tk.Toplevel(main2)
        notepad.title("Notepad")
        notepad.geometry("640x500")
        notepad.resizable(False, False)
        notes_file = "notes_DM"

        def save_notes():
            with open(notes_file, "w", encoding="utf-8") as f:
                f.write(text_box.get("1.0", tk.END))
        
        def on_close():
            save_notes()
            notepad.destroy()
        
        text_box = tk.Text(notepad, wrap=tk.WORD)
        text_box.pack(expand=True, fill=tk.BOTH)
        
        if os.path.exists(notes_file):
            with open(notes_file, "r", encoding="utf-8") as f:
                text_box.insert(tk.END, f.read())
        
        save_btn = tk.Button(notepad, text="Save", bg="lightgreen", command=save_notes)
        save_btn.pack(side=tk.BOTTOM, fill=tk.X)
        notepad.protocol("WM_DELETE_WINDOW", on_close)

    def open_calc():
        calc = tk.Toplevel(main2) 
        calc.title("Calculator")

        frame = tk.Frame(calc, bg="skyblue", padx=10)
        frame.pack()

        entry = tk.Entry(frame, relief=SUNKEN, borderwidth=3, width=30)
        entry.grid(row=0, column=0, columnspan=3, ipady=2, pady=2)

        def click(num):
            entry.insert(tk.END, num)

        def equal():
            try:
                res = str(eval(entry.get()))
                entry.delete(0, tk.END)
                entry.insert(0, res)
            except:
                tk.messagebox.showinfo("Error", "Syntax Error")

        def clear():
            entry.delete(0, tk.END)

        buttons = [
            ('1', 1, 0), ('2', 1, 1), ('3', 1, 2),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2),
            ('7', 3, 0), ('8', 3, 1), ('9', 3, 2),
            ('0', 4, 1), ('+', 5, 0), ('-', 5, 1),
            ('*', 5, 2), ('/', 6, 0)
        ]

        for txt, r, c in buttons:
            tk.Button(frame, text=txt, padx=15, pady=5, width=3, command=lambda t=txt: click(t)).grid(row=r, column=c, pady=2)

        tk.Button(frame, text="Clear", padx=15, pady=5, width=12, command=clear).grid(row=6, column=1, columnspan=2, pady=2)
        tk.Button(calc, text="=", padx=15, pady=5, width=9, command=equal).grid(row=7, column=0, columnspan=3, pady=2)

    def open_paint():
        paint_window = tk.Toplevel(main2)
        paint_window.title("Paint")
        paint_window.geometry("1000x750")

        canvas = tk.Canvas(paint_window, width=800, height=650, bg="white")
        canvas.pack(pady=10)

        tk.Label(paint_window, text="Hold and drag left mouse button to draw.").pack()

        drawing_data = []

        def draw(event):
            x1, y1 = (event.x - 3), (event.y - 3)
            x2, y2 = (event.x + 3), (event.y + 3)
            colour = "#000000"
            canvas.create_line(x1, y1, x2, y2, fill=colour, width=2)
            drawing_data.append({
                "x1": x1, "y1": y1,
                "x2": x2, "y2": y2,
                "color": colour
            })

        def save_to_json():
            with open("drawing_DM.json", "w") as f:
                json.dump(drawing_data, f)
            print("Drawing saved to drawing_DM.json")

        def load_from_json():
            nonlocal drawing_data  # <- ensures we modify the local list
            try:
                with open("drawing_DM.json", "r") as f:
                    loaded_data = json.load(f)
                canvas.delete("all")  # clear before loading
                for line in loaded_data:
                    canvas.create_line(
                        line["x1"], line["y1"],
                        line["x2"], line["y2"],
                        fill=line["color"], width=2
                    )
                drawing_data = loaded_data  # update the list
                print("Drawing loaded from drawing_DM.json")
            except FileNotFoundError:
                print("No saved drawing found.")

        def clear_canvas():
            nonlocal drawing_data
            canvas.delete("all")
            drawing_data = []
            print("Canvas cleared.")

        canvas.bind("<B1-Motion>", draw)

        button_frame = tk.Frame(paint_window)
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="Save", command=save_to_json).pack(side="left", padx=5)
        tk.Button(button_frame, text="Load", command=load_from_json).pack(side="left", padx=5)
        tk.Button(button_frame, text="Clear", command=clear_canvas).pack(side="left", padx=5)

        load_from_json()  # automatically load on window open

    roller_button = tk.Button(main2, text="Dice Roller", bg="teal", width = 20, height=5, command=open_roller)
    roller_button.grid(row=0, column=0)
    notes_button = tk.Button(main2, text='Notepad', bg='teal',width=20, height=5, command=open_notes)
    notes_button.grid(row=0, column=1)
    calc_button = tk.Button(main2, text="Calculator", bg='teal', width= 20, height=5, command=open_calc,)
    calc_button.grid(row=0, column=2)
    paint_button = tk.Button(main2, text="painter" ,bg='teal', width=20, height=5, command=open_paint)
    paint_button.grid(row=1, column=0)

player_button = tk.Button(first, text="Player UI", bg="teal", width = 20, height=5, command=open_player)
player_button.grid(row=0, column=0)

master_button = tk.Button(first, text="Dungeon master UI", bg="teal", width = 20, height=5, command=open_master)
master_button.grid(row=0, column=1)

first.mainloop()