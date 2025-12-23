def nilai_UTS (uts1,uts2):
    if uts1 > uts2 :
        n = 0.65 * uts1 - 0.35 * uts2
    else:
        n = 0.35 * uts1 - 0.65 * uts2
    return n
