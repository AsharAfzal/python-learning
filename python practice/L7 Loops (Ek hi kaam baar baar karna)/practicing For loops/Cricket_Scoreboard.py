balls = ['1','2','3','4','5','6']
runs = [4, 6, 0, 1, 2, 4]

current_total = 0

for i in range(len(runs)):
    current_total += runs[i] #yaha pe current total m har ball ke runs add ho rhe h
    print(f"ball {balls[i]} runs: {runs[i]} current total: {current_total}") #ye line loop k andar chlegi aur har ball ke baad current total print karegi

#isko bhr rakha h is lye ye loop se bhr agi abye sirf last m chlegi aur match ke end m final score print karegi
print("-" * 30)
print(f"Match is over, final score: {current_total}")
