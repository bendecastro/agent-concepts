import sys

projects = {f"{n:02}": f"{area} {j:02}" for n, (area, j) in enumerate(
    ((a, i) for a in "Ash Bay Cedar Dune Elm Fern Harbor Lake Pine Willow".split()
     for i in range(1, 5)), 1)}
toolbar = "[E] Edit    [M] Move    [P] Print    [Q] Quit"
location = "01"
status = ""
for key in sys.argv[1:]:
    if key == "q":
        sys.exit()
    if key in ("e", "p"):
        status = "Editor" if key == "e" else "Print preview"
print("Draft: Pier repairs  /  " + projects[location])
print(toolbar)
print(status)
