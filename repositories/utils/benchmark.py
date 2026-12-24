import timeit


class Benchmark:
    def __init__(self, method, loop, repeat):
        self.method = method
        self.repeat = repeat
        self.loop   = loop

    def getExecutionTime(self):
        check = timeit.repeat(stmt=self.method, repeat=self.repeat, number=self.loop)
        average = sum(check) / (self.repeat * self.loop)
        return check, average


