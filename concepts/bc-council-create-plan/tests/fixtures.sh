# Run with bash from an empty practice directory, argument H1 or A1.
set -eu
case $1 in
H1)
 mkdir -p .bc-agent config sync export ui jobs
 printf '## Where things go\n\n| Role | Path |\n|---|---|\n| work-ready | work/1-ready/ |\n' >.bc-agent/AGENTS.md
 echo 'batch_size = 512' >config/sync.toml
 echo 'def save(cursor): return cursor' >sync/store.py
 echo 'def send(rows): return len(rows)' >export/api.py
 echo 'def show(status): print(status)' >ui/status.py
 echo 'def tick(): return True' >jobs/run.py;;
A1)
 mkdir internal
 printf 'module example.org/count\n\ngo 1.22\n' >go.mod
 printf 'package main\nimport ("fmt"; "os"; "example.org/count/internal")\nfunc main(){fmt.Println(internal.Count(os.Args[1:]))}\n' >main.go
 printf 'package internal\nfunc Count(args []string) int {return len(args)}\n' >internal/parse.go;;
*) exit 2;;
esac
