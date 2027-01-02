s = input()

score = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'F': 0.0}
t = {'+': 0.3, '0': 0.0, '-': -0.3}

if s == 'F':
    print(0.0)
else:
    print(score[s[0]] + t[s[1]])