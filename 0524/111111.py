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
    match fromtemp:
        case "C":
            match totemp:
                case "F":
                    temp = temp * 9 / 5 +32
                case "K":
                    temp = temp +273.15
                case "R":
                    temp = (temp + 273.15) * 9 / 5
        case "F":
            match totemp:
                case "C":
                    temp = (temp - 32) * 5 /9
                case "K":
                    temp = (temp + 459.67) * 5 /9
                case "R":
                    temp = temp + 459.67
        case "K":
            match totemp:
                case "C":
                    temp = temp - 273.15
                case "F":
                    temp = temp * 9/5 - 459.67
                case "R":
                    temp = temp * 9/5
        case "R":
            match totemp:
                case "C":
                    temp = (temp - 491.67) * 5 /9
                case "F":
                    temp = temp - 459.67
                case "K":
                    temp = temp * 5 / 9
        case _:
            temp
    return temp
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
