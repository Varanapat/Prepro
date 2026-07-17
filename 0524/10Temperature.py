"""Calculate the temperature"""
def first_step():
    """DD"""
    temp = float(input())
    fromtemp = input().upper()
    totemp = input().upper()
    converted_temp = convert_temp(temp,fromtemp,totemp)
    converted_word = convert_word(totemp)
    print(f"{converted_word}{converted_temp:.2f}")
def convert_temp(temp,fromtemp,totemp):
    """This method is about canvert the temperature"""
    if fromtemp == totemp:
        return temp
    if fromtemp == "C":
        if totemp == "F":
            return temp * 9 / 5 +32
        if totemp == "K":
            return temp +273.15
        if totemp == "R":
            return (temp + 273.15) * 9 / 5
    if fromtemp == "F":
        if totemp == "C":
            return (temp - 32) * 5 /9
        if totemp == "K":
            return (temp + 459.67) * 5 /9
        if totemp == "R":
            return temp + 459.67
    if fromtemp == "K":
        if totemp == "C":
            return temp - 273.15
        if totemp == "F":
            return temp * 9/5 - 459.67
        if totemp == "R":
            return temp * 9/5
    if fromtemp == "R":
        if totemp == "C":
            return (temp - 491.67) * 5 /9
        if totemp == "F":
            return temp - 459.67
        if totemp == "K":
            return temp * 5 / 9
def convert_word(totemp):
    """This method is about canvert the word to a official name.Especially for the output"""
    if totemp == "C":
        return "Celsius = "
    if totemp == "K":
        return "Kelvin = "
    if totemp == "F":
        return "Fahrenheit = "
    if totemp == "R":
        return "Rankine = "
    return None
first_step()
