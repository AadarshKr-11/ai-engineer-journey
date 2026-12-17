import time
with open("week01/prices.csv") as f:
    print(f.closed)
print(f.closed)

f = open("week01/prices.csv")
print(f.closed)
f.close()
print(f.closed)

class Timer:
    def __enter__(self):
        self.start = time.time()
        print("enter")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed_time = time.time() - self.start 
        print(self.elapsed_time)
        print("exit")

with Timer():
    time.sleep(1)
    1/0
    print("This line never runs")