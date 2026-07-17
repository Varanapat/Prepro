"""This is about building a cage  for five animals"""
def find_the_size(a,b,c,d,e):
    maxcage = max(len(a),len(b),len(c),len(d),len(e))
    base_cage = "-" * (maxcage + 4)
    def space(x):
        diff = maxcage - len(x)
        w1 = diff // 2
        w2 = diff - w1
        inner_cage = f"| {' ' * w1}{x}{' ' *w2} |"
        print(base_cage)
        print(inner_cage)
        print(base_cage)
    space(a)
    space(b)
    space(c)
    space(d)
    space(e)
find_the_size(input(),input(),input(),input(),input())
