import FreeSimpleGUI as sg
import json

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


sg.theme('Dark Blue 3')  # please make your creations colorful

layout = [  [sg.Text('Format Is:', justification="center",expand_x=True)],
            [sg.Text('[CHARACTER SECTION]')],
            [sg.Text('Identifier0 | Name0 | Image Path0')],
            [sg.Text('Identifier1 | Name1 | Image Path1')],
            [sg.Text('[SCRIPT SECTION]')],
            [sg.Text('IdentifierX | Line0')],
            [sg.Text('IdentifierX | Line1')],
            [sg.Text('...')],
            [sg.Text('-----------------------------------------------------------------',justification="center",expand_x=True)],
            [sg.Text('File to Compile')],
            [sg.Input(), sg.FileBrowse()], 
            [sg.Text('Output Folder')],
            [sg.Input(), sg.FolderBrowse()],
            [sg.OK(), sg.Cancel()]] 

window = sg.Window('Script Compiler', layout)

event, values = window.Read()

while event=="OK":
    if values["Browse"]=="":
        sg.popup_quick("No File Selected!")
        event, values = window.Read()
        continue

    if values["Browse0"]=="":
        values["Browse0"] = values["Browse"][:values["Browse"].rindex('/')+1]

    fName = '/' + values["Browse"][values["Browse"].rindex('/')+1:values["Browse"].rindex('.txt')]

    file = open(values["Browse"])

    lines = file.readlines()

    file.close()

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

    mode = 0

    for x in lines:
        x = x.strip()
        if x=='':
            continue
        if x.startswith('#'):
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

    json_output = json.dumps(output, indent=4)

    out = open(values["Browse0"] + fName + ".json","w")

    out.write(json_output)

    out.close()

    sg.popup_quick("Success!")

    event, values = window.Read()

window.close()