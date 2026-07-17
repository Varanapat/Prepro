"""This is five animal cage"""
def main():
    a = input()
    b = input()
    c = input()
    d = input()
    e = input()
    maxicage = max(len(a),len(b),len(c),len(d),len(e))
    def cagebycage(x):
        diff = maxicage - len(x) - 2
        if diff % 2 == 0:
            w1 = diff // 2
            w2 = diff // 2
        else:
            w1 = diff // 2
            w2 = diff // 2 + 1
        base_ca = "-" * (maxicage+4)
        inner_ca = f"|{' ' * w1}{x}{' ' * w2}|"
        print(f"{base_ca}\n{inner_ca}\n{base_ca}")
    cagebycage(a)
    cagebycage(b)
    cagebycage(c)
    cagebycage(d)
    cagebycage(e)
main()
