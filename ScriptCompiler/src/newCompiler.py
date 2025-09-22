import customtkinter
import tkinter as tk
import json
import sys

currentfile = ""
lastText = [""]
text = []
saved = True

def openFile():
    global currentfile
    currentfile = customtkinter.filedialog.askopenfilename()
    file = open(currentfile)
    text = file.readlines()
    file.close()
    entry.delete("0.0","end")
    for x in range(len(text)):
        entry.insert(str(x+1) + ".0",text[x])

def readCharacter(out,x):
    data = x.split('|')
    out["reference"].append(data[0].strip())
    out["speakers"].append({"name":data[1].strip(), "profile_image": data[2].strip()})

def readDialogue(out,x):
    line = x.split('|')
    if(line[0].strip() != '$'):
        line[0] = out["reference"].index(line[0].strip())
    else:
        line[0] = -1;
    out["script"]["speaker"].append(line[0])
    out["script"]["lines"].append(line[1].strip())

def process(output, x ,mode):
    if(mode == 0):
        readCharacter(output,x)
    elif(mode == 1):
        readDialogue(output,x)

def compile(script):
    lines = script.split('\n')

    charRef = []
    characters = []
    speaker = []
    dialogue = []
    output = {
        "speakers":characters,
        "script":{
            "speaker":speaker,
            "lines": dialogue
        },
        "reference":charRef
    }

    mode = 0;

    for x in lines:
        x = x.strip()
        if x=='' or x.startswith('#'):
            continue
        if x.startswith('['):
            if x=="[CHARACTER SECTION]":
                mode = 0
                continue
            elif x=="[DIALOGUE SECTION]":
                mode = 1
                continue
        process(output,x,mode)

    output.pop("reference")

    return(json.dumps(output, indent=4))

def saveScript():
    global saved
    defName = ""
    defDir = ""
    if(currentfile != ''):
        defName = currentfile[currentfile.rfind('/')+1:]
        defDir = currentfile[:currentfile.rfind('/')+1]
    script = entry.get("1.0","end")
    saveLoc = customtkinter.filedialog.asksaveasfile(initialfile=defName,initialdir=defDir,filetypes=[("Text Files","*.txt"),("All Files","*.*")])
    if(saveLoc != None):
        file = open(saveLoc.name,"w")
        file.writelines(script)
        file.close()
        saved = True
        return("saved")
    else:
        return("cancel")

def exportScript():
    defName = ""
    defDir = ""
    if(currentfile != ''):
        defName = currentfile.split('/')[-1].split('.')[0] + ".json"
        defDir = currentfile[:currentfile.rfind('/')+1]
    script = entry.get("1.0","end")
    compiled = compile(script)
    saveLoc = customtkinter.filedialog.asksaveasfile(initialfile=defName,initialdir=defDir,filetypes=[("JSON Files","*.json"),("Text Files","*.txt"),("All Files","*.*")])
    if(saveLoc != None):
        file = open(saveLoc.name,"w")
        file.writelines(compiled)
        file.close()
        return("saved")
    else:
        return("cancel")

def exitSeq():
    save = "no"
    if not saved:
       save = tk.messagebox.askquestion(title="Save?",message="You haven't saved this file yet.\nWould you like to save before exiting?")
    if save=="yes":
        save = saveScript()
    if save!="cancel":
        sys.exit()

app = customtkinter.CTk()
app.title("Script Compiler")
app.geometry("960x540")
#app.iconbitmap("C:/Users/owner/Desktop/Projects/josei-game-jam-2025/Scripts/ScriptCompiler/src/convert.ico")
app.grid_columnconfigure(0,weight=1)

frame = customtkinter.CTkFrame(app,border_color="white",border_width=1)
frame.grid_rowconfigure(0, weight=1)
frame.grid_columnconfigure(0,weight=1)
frame.grid_columnconfigure(1,weight=30)
frame.grid(row=0,column=0,columnspan=5,sticky="nsew")

lineNum = customtkinter.CTkTextbox(frame,width=1,wrap="none",activate_scrollbars=False)
lineNum.grid(row=0,column=0,sticky="nsew")
lineNum.tag_config("right",justify="right")
lineNum.insert("1.0","1")
lineNum.configure(state="disabled")
lineNum.tag_add("right","1.0","end")
entry = customtkinter.CTkTextbox(frame,border_color="white",border_width=1,activate_scrollbars=False)
entry.grid(row=0,column=1,sticky="nsew")

def syncScroll(*args):
    lineNum.yview(*args)
    entry.yview(*args)

def yscroll_and_callback(*args):
    lineNum.yview_moveto(args[0])
    entry.yview_moveto(args[0])
    bar.set(args[0],args[1])

bar = customtkinter.CTkScrollbar(frame,orientation="vertical",command=syncScroll)
bar.grid(row=0,column=2,sticky="ns")

entry.configure(yscrollcommand=yscroll_and_callback)
lineNum.configure(yscrollcommand=yscroll_and_callback)

def checkTextChanged():
    global lastText
    global saved
    currentNums = lineNum.get("1.0","end-1c")
    currentText = entry.get("1.0","end-1c")
    if currentText != lastText[0]:
        saved = False
        lastText[0] = currentText
        amtLine = currentNums.count("\n") + 1
        amtText = currentText.count("\n") + 1
        if amtText == 1:
            lineNum.configure(state="normal")
            lineNum.delete("0.0","end")
            lineNum.insert("1.0","1","right")
            lineNum.configure(state="disabled")
        elif amtLine != amtText:
            if amtLine > amtText:
                lineNum.configure(state="normal")
                lineNum.delete(str(amtText+1) + ".0","end")
                lineNum.configure(state="disabled")
            else:
                for x in range(amtLine,amtText):
                    lineNum.configure(state="normal")
                    lineNum.insert(str(amtText+1) + ".0","\n" + str(x+1),"right")
                    lineNum.configure(state="disabled")

    app.after(100,checkTextChanged)

checkTextChanged()

app.grid_rowconfigure(0,weight=50)
app.grid_rowconfigure(1,weight=1)

#for x in range(10):
    #app.grid_rowconfigure(x, weight=1)

app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)
app.grid_columnconfigure(2, weight=1)
app.grid_columnconfigure(3, weight=1)
app.grid_columnconfigure(4, weight=1)
button_open = customtkinter.CTkButton(app, text="Open", command=openFile,width=1)
button_save = customtkinter.CTkButton(app, text="Save", command=saveScript,width=1)
button_export = customtkinter.CTkButton(app, text="Export", command=exportScript,width=1)
button_exit = customtkinter.CTkButton(app, text="Exit", command=exitSeq,width=1)
button_open.grid(row=1, column=0, padx=20, pady=10, sticky="sew")
button_save.grid(row=1, column=1, padx=20, pady=10, sticky="sew")
button_export.grid(row=1, column=2, padx=20, pady=10, sticky="sew")
button_exit.grid(row=1, column=4, padx=20, pady=10, sticky="sew")

app.protocol("WM_DELETE_WINDOW", exitSeq)

app.mainloop()