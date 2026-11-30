import logging
import re
from math import sqrt


def triForDraw(astr, bstr, cstr):
    inputs = [astr, bstr, cstr]
    logging.info(f"Tri Input Lengths a: {astr}\tb: {bstr}\tc: {cstr}\t")
    pattern = re.compile(r'^[1-9](?:\.\d)?$')
    validInput = True
    for str in inputs:
        validInput *= bool(re.match(pattern, str))
    if validInput:
        logging.info("Tri Inputs valid")
        a = float(astr)
        b = float(bstr)
        c = float(cstr)
        isTri = a < b + c
        isTri *= b < a + c
        isTri *= c < a + b
        if not isTri:
            logging.warning("Inputs do not make tri")
            return "не треугольник", [(-1, -1), (-1, -1), (-1, -1)]
        else:
            cx = int(((b ** 2) + (c ** 2) - (a ** 2)) / (2 * c))
            cy = int(sqrt((b ** 2) - (cx ** 2)))
            coordA = (0, 0)
            coordB = (b, 0)
            coordC = (cx, cy)
            coordArr = [coordA, coordB, coordC]
            logging.info(f"Tri Input Coords a: {coordA}\tb: {coordB}\tc: {coordC}\t")
            triType = (a == b) + (a == c) + (b == c)
            logging.info(f"Tritype {triType.__str__()}")
            if triType == 0:
                return "разносторонний", coordArr
            elif triType == 1:
                return "равнобедренный", coordArr
            else:
                return "равносторонний", coordArr
    else:
        logging.warning("Tri inputs invalid")
        return "не треугольник", [(-2, -2), (-2, -2), (-2, -2)]


