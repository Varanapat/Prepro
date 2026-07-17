"""This is dotA"""
def main():
    """W CATACLYSM BOOM"""
    spell = {"QQQ" : "COLD SNAP",
             "QQW" : "GHOST WALK","QWQ" : "GHOST WALK","WQQ" : "GHOST WALK",
             "QQE" : "ICE WALL","QEQ" : "ICE WALL","EQQ" : "ICE WALL",
             "WWW" : "E.M.P",
             "WWQ" : "TORNADO","WQW" : "TORNADO","QWW" : "TORNADO",
             "WWE" : "ALACRITY","WEW" : "ALACRITY","EWW" : "ALACRITY",
             "EEE" : "SUN STRIKE",
             "EEQ" : "FORGE SPIRIT","EQE" : "FORGE SPIRIT", "QEE" : "FORGE SPIRIT",
             "EEW" : "CHAOS METEOR", "EWE" : "CHAOS METEOR", "WEE" : "CHAOS METEOR",
             "QWE" : "DEFEANING BLAST", "QEW" : "DEFEANING BLAST", "WQE" : "DEFEANING BLAST",
             "WEQ" : "DEFEANING BLAST","EWQ" : "DEFEANING BLAST","EQW" : "DEFEANING BLAST"
             }
    x = input().upper()
    d,s = "",""
    skill,used = "",""
    waiting = ""
    for i in x:
        if i in ("Q","W","E"):
            skill = process_se(skill,i)
            if waiting == "SUN STRIKE":
                used += "SUN STRIKE, "
                waiting = ""

        if i == "R":
            if skill in spell:
                s,d = process_skill(skill,spell,s,d)

            if waiting == "SUN STRIKE":
                used+= "SUN STRIKE, "
                waiting = ""
# d s never have same skill,so can use same variable... (**** PERHAPS ****)
        if i == "S":
            if s:
                waiting, used = process_spell(s,waiting,used)

        if i == "D":
            if d:
                waiting, used = process_spell(d,waiting,used)

    used += "SUN STRIKE, " if waiting == "SUN STRIKE" else ""
    if not used:
        print("EZ MID")
    else:
        print(used.rstrip(", "))

def process_se(skill,i):
    """1"""
    skill += i
    if len(skill) > 3:
        skill = skill[1:]
    return skill

def process_skill(skill, spell, s, d):
    """2"""
    if not s:
        return spell[skill], d
    if s and spell[skill] != s:
        return spell[skill], s
    return s, d

def process_spell(spell, waiting, used):
    """3"""
    if spell == "SUN STRIKE":
        if waiting == "SUN STRIKE":
            used += "CATACLYSM BOOM !!!, "
            waiting = ""
        else:
            waiting = "SUN STRIKE"
    else:
        if waiting == "SUN STRIKE":
            used += "SUN STRIKE, "
            waiting = ""
        used += spell + ", "
    return waiting, used

main()
