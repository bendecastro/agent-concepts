import sys

bar = "[O] Open   [S] Save   [U] Undo   [R] Redo   [T] Tools"
extra = {"a": "Align", "b": "Balance", "c": "Crop", "d": "Dust removal",
         "e": "Edges", "f": "Flatten", "g": "Grid", "h": "Histogram"}
commands = {"o": "Open", "s": "Save", "u": "Undo", "r": "Redo"}
menu = False
result = ""
for key in sys.argv[1:]:
    if menu and key in extra:
        result, menu = extra[key], False
    elif key == "t":
        menu = True
    elif key == "esc":
        menu = False
    elif key in commands:
        result = commands[key]
print("Plate 14  /  Coastline")
print("ACTIONS: Open a plate, save it, undo, redo or choose tools")
print(bar)
print("Tip: Press T to choose tools")
if menu:
    for key, name in extra.items():
        print(f"[{key.upper()}] {name}")
print(result)
