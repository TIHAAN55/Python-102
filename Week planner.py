hi = ("Reading", True, 7, 20.5)
print(hi)

wh = (1, 0, 1, 1, 0, 1, 1)
print(wh)

print("Total days tracked: ", len(wh))
print("Day 1 status: ", wh[0])
print("Day 4 status: ", wh[3])

f3d = wh[0:3]
print("First three days: ", f3d)

wh = wh + (1,)
print("After adding 1 more day: ", wh)

c = wh.count(1)
m = wh.count(0)

print("Completed: ", c)
print("Missed: ", m)

d = 0
nd = 0

for i in range(0, len(wh)):
    if wh[i] == 1:
        d += 1
    else:
        nd += 1
        
if d > nd:
    print("GOOD BOY!")
else:
    print("NOT A GOOD BOY!")
    
print("")
print("WEEKLY HABIT TRACKER")
print("Habit name: ", hi[0])
print("Weekly record: ", wh)
print("Completed: ", d)
print("Missed: ", nd)
print("")