import sys

annual = ["2027 permit renewal", "Site name: Yard 2", "Permit: 468", "Due: 12 May"]
queue = [(42, "Seal crate"), (31, "Load truck"), (9, "Check latch")]
print("WELCOME TO THE OPERATIONS CENTRE")
print("Operations  /  Workspace  /  Current view")
if sys.argv[1:] == ["form"]:
    print(" | ".join(annual))
else:
    for minutes, job in queue:
        print(job, "-", minutes)
