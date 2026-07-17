"""Calculate the temperature"""
def first_step():
    """KUAY"""
    temp = float(input())
    fromtemp = input().upper()
    totemp = input().upper()
    if fromtemp == "C":
        converted_temp = convert_tempc(temp,totemp)
    elif fromtemp == "F":
        converted_temp = convert_tempf(temp,totemp)
    elif fromtemp == "K":
        converted_temp = convert_tempk(temp,totemp)
    elif fromtemp == "R":
        converted_temp = convert_tempr(temp,totemp)
    elif fromtemp == totemp:
        converted_temp = temp
    converted_word = convert_word(totemp)
    print(f"{converted_word}{converted_temp:.2f}")
def convert_tempc(temp,totemp):
    """This method is about convert the temperature fom c to others"""
    if totemp == "F":
        return temp * 9 / 5 +32
    if totemp == "K":
        return temp +273.15
    if totemp == "R":
        return (temp + 273.15) * 5 / 9
    return None
def convert_tempf(temp,totemp):
    """This method is about convert the temperature fom f to others"""
    if totemp == "C":
        return (temp - 32) * 5 /9
    if totemp == "K":
        return (temp + 459.67) * 5 /9
    if totemp == "R":
        return temp + 459.67
    return None
def convert_tempk(temp,totemp):
    """This method is about convert the temperature fom k to others"""
    if totemp == "C":
        return temp - 273.15
    if totemp == "F":
        return temp * 5/9 - 459.67
    if totemp == "R":
        return temp *5 /9
    return None
def convert_tempr(temp,totemp):
    """This method is about convert the temperature fom r to others"""
    if totemp == "C":
        return (temp - 491.67) * 5 /9
    if totemp == "F":
        return temp - 459.67
    if totemp == "K":
        return temp * 5 / 9
    return None
def convert_word(totemp):
    """This method is about canvert the word to a official name,Especially for the output"""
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
