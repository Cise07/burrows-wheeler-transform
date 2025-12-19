
def bwt (stringa,divisore_inizio,divisore_fine):

    s_upper=stringa.upper()

    s_upper=f"{divisore_inizio}{s_upper}{divisore_fine}"
    
    #tabella = [f"{s_upper[i:]}{s_upper[:i]}" for i in range(len(s_upper))]
    tabella=[]
    for i in range(0,len(s_upper)):

        tabella.append(f"{s_upper[i:]}{s_upper[:i]}")

    tabella_ordinata=sorted(tabella)

    ultima_colonna=[riga[-1] for riga in tabella_ordinata]

    return "".join(ultima_colonna)

