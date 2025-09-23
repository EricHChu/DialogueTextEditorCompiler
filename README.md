# DialogueTextEditorCompiler
Text editor for dialogue that also compiles to json

## To Run:
#### Quick Version:
In EditorConverter
1. Download the Editor Compiler.exe and _internal folder
2. Place them in the same directory
3. Run the .exe

#### One File Version:
In the SlowOneFile folder
1. Download the .exe
2. Run the .exe

## Format is:

[CHARACTER SECTION] \
Identifier0 | Name0 | Image_Path0 \
Identifier1 | Name1 | Image_Path1 \
[DIALOGUE SECTION] \
IdentifierX | Line0 \
IdentifierX | Line1 \
...

### There is a sample dialogue and json object output in the sample folder.


### Source code is stored in the ScriptCompiler/src folder, compiler.py contains the old file converter and newCompiler.py contains the new editor version.