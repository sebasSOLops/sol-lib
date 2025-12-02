class Counter():
    january, december = [1,31], [2,31]
    
    december_weekend = [6,7,13,14,20,21,27,28]
    january_weekend  = [4,5,11,12,25,26]

    december_dayoff = [8,24,25,31]
    january_dayoff  = [1,6]

    december_fridays = [5,12,19]
    january_fridays  = [3,10,17,24,31]

    december_intensive_shift = [22,23,26,29,30]

    TOTAL_HOURS = None
    TOTAL_DAYS  = None

    def __init__(self, hours = 400, done = 0):
        self.hours = hours
        self.done = done
        self.last = []

        self.calc()

    def calc(self):
        Counter.TOTAL_HOURS = self.done + 0
        Counter.TOTAL_DAYS = 0

        for i in range(Counter.december[0], Counter.december[1] + 1):
            if self.TOTAL_HOURS + 7 > 400 or self.TOTAL_HOURS + 8 > 400:  
                break


            if   (i in Counter.december_weekend) or (i in Counter.december_dayoff):           self.additive(0,0); self.last.append(f"december {i}:{0} hours, total hours: {self.TOTAL_HOURS}:weekend:") 
            elif (i in Counter.december_fridays) or (i in Counter.december_intensive_shift):  self.additive(7,1); self.last.append(f"december {i}:{7} hours, total hours: {self.TOTAL_HOURS}")
            else:                                                                             self.additive(8,1);self.last.append(f"december {i}:{8} hours, total hours: {self.TOTAL_HOURS}")


        for i in range(Counter.january[0], Counter.january[1] + 1):
            if self.TOTAL_HOURS + 7 > 400 or self.TOTAL_HOURS + 8 > 400:  
                break

            if   (i in Counter.january_weekend) or (i in Counter.january_dayoff): self.additive(0,0);self.last.append(f"january {i}:{0} hours, total hours: {self.TOTAL_HOURS}:weekend:")
            elif (i in Counter.january_fridays):                                  self.additive(7,1);self.last.append(f"january {i}:{7} hours, total hours: {self.TOTAL_HOURS}")
            else:                                                                 self.additive(8,1);self.last.append(f"january {i}:{8} hours, total hours: {self.TOTAL_HOURS}")

    def additive(self, hours, days):
            Counter.TOTAL_HOURS += hours
            Counter.TOTAL_DAYS += days


out = Counter(done = 195)


for i in out.last: print(i)



