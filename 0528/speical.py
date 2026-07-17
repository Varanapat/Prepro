"""a, v, u, t หรือ s"""
import math as m
def unknown_or_not(in_in):
    """Find out that in put is Unknown or not"""
    if in_in == "Unknown":
        return in_in
    return float(in_in)
def linear():
    """Find the answer"""
    a = unknown_or_not(input())
    v = unknown_or_not(input())
    u = unknown_or_not(input())
    t = unknown_or_not(input())
    s = unknown_or_not(input())
    find = input()
    if find == "a":
        value = find_a(a,v,u,t,s)
    elif find == "v":
        value = find_v(a,v,u,t,s)
    elif find == "u":
        value = find_u(a,v,u,t,s)
    elif find == "t":
        value = find_t(a,v,u,t,s)
    elif find == "s":
        value = find_s(a,v,u,t,s)
    if value == "Error":
        print(value)
    else:
        print(f"{find} = {value:.2f}")
def find_v(a,v,u,t,s):
    """"Find the value v"""
    qwer = "Unknown"
    if v != qwer:
        v += 0
    elif qwer not in (u,a,t):
        v = u + (a * t)
    elif qwer not in (s,u,t):
        v = (2 * s) / t - u
    elif qwer not in (u,a,s):
        v = m.sqrt(u**2 + 2 * a * s)
    else:
        v = "Error"
    return v
def find_u(a,v,u,t,s):
    """"Find the value u"""
    qwer = "Unknown"
    if u != qwer:
        u += 0
    elif qwer not in (v,a,t):
        u = v - a * t
    elif qwer not in (s,a,t):
        u = (s - 0.5 * a * t ** 2) / t
    elif qwer not in (s,t,v):
        u = (2 * s / t) - v
    elif qwer not in (v,a,s):
        u = m.sqrt(v ** 2 - 2 * a * s)
    else:
        u = "Error"
    return u
def find_a(a,v,u,t,s):
    """Find the value a"""
    qwer = "Unknown"
    if a != qwer:
        a += 0
    elif qwer not in (v,u,t):
        a = (v - u) / t
    elif qwer not in (v,u,s):
        a = (v ** 2 - u ** 2 ) / (2 * s)
    elif qwer not in (s,u,t):
        a = (s - u * t ) * 2 / t ** 2
    else:
        a = "Error"
    return a
def find_s(a,v,u,t,s):
    """Find the value s"""
    qwer = "Unknown"
    if s != qwer:
        s += 0
    elif qwer not in (u,v,t):
        s = 0.5 * (u + v) * t
    elif qwer not in (v,u,a):
        s = (v ** 2 - u ** 2) / (2 * a)
    elif qwer not in (u,t,a):
        s = u * t + 0.5 * a * t ** 2
    else:
        s = "Error"
    return s
def find_t(a,v,u,t,s):
    """Find the value t"""
    qwer = "Unknown"
    if t != qwer:
        t += 0
    elif qwer not in (v,a,u):
        t = (v - u) / a
    elif qwer not in (s,u,t,a):
        t = ((-u) + m.sqrt(u ** 2 + 2 * a * s)) / a
    elif qwer not in (v,u,s):
        t = 2 * s / (u + v)
    else:
        t = "Error"
    return t
linear()
