class Scheduler:
    def __init__(self):
        self.pending = []

    def enqueue(self, callback):
        self.pending.append(callback)

    def advance(self, index=0):
        self.pending.pop(index)()


class TaskQueue:
    def __init__(self, scheduler):
        self.scheduler = scheduler
        self.total = 0

    def submit(self, amount, completed):
        def prepare():
            self.total += amount
            self.scheduler.enqueue(completed)

        self.scheduler.enqueue(prepare)
