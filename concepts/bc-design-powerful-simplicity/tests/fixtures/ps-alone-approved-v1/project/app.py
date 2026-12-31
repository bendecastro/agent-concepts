import sys

projects = {f"{n:02}": f"{area} {j:02}" for n, (area, j) in enumerate(
    ((a, i) for a in "Ash Bay Cedar Dune Elm Fern Harbor Lake Pine Willow".split()
     for i in range(1, 5)), 1)}
toolbar = "[E] Edit    [M] Move    [P] Print    [Q] Quit"
location = "01"
status = ""
panel = False
query = ""
for key in sys.argv[1:]:
    if panel:
        if key == "esc":
            panel = False
        elif key in projects:
            location = key
            panel = False
        else:
            query = key
        continue
    if key == "m":
        panel, query = True, ""
    if key == "q":
        sys.exit()
    if key in ("e", "p"):
        status = "Editor" if key == "e" else "Print preview"
print("Draft: Pier repairs  /  " + projects[location])
print(toolbar)
print(status)
if panel:
    print("Move to project  /  Type name or code  /  Esc cancels")
    matches = [(k, v) for k, v in projects.items() if query.lower() in v.lower()]
    for code, name in matches[:8]:
        print(code, name)
    if len(matches) > 8:
        print("Type more to narrow the list")
    if not matches:
        print("No matches. Try another name.")
