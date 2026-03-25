import math

class MyRange:
    def __init__(self, start, end=None, step=None):
        if end is None:
            self.orig_start = 0
            self.orig_end = start
        else:
            self.orig_start = start
            self.orig_end = end
        self.orig_step = step if step is not None else (1 if self.orig_start < self.orig_end else -1)

        if not all(isinstance(x, (int, float)) for x in [self.orig_start, self.orig_end, self.orig_step]):
            raise TypeError("Arguments must be numbers")
        self.current_start = self.orig_start

    def __len__(self):
        diff = self.orig_end - self.orig_start
        length = math.ceil(diff / self.orig_step)
        return max(0, length)

    def __getitem__(self, index):
        length = len(self)
        if index < 0:
            index += length
        if 0 <= index < length:
            return self.orig_start + (index * self.orig_step)
        else:
            raise IndexError("MyRange index out of range")

    def __iter__(self):
        self.current_start = self.orig_start
        return self

    def __next__(self):
        step = self.orig_step
        if (step > 0 and self.current_start < self.orig_end) or \
           (step < 0 and self.current_start > self.orig_end):
            value = self.current_start
            self.current_start += step
            return value
        raise StopIteration

    def __str__(self):
        return f"{self.__class__.__name__}({self.orig_start}, {self.orig_end}, {self.orig_step})"

