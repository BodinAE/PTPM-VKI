import logging
from math import sqrt
import re


def triForDraw(astr, bstr, cstr):
    inputs = [astr, bstr, cstr]
    logging.debug(f"Tri Input Lengths a: {astr}\tb: {bstr}\tc: {cstr}\t")
    pattern = re.compile(r'^[1-9](?:\.\d)?$')
    triType = "не треугольник"
    triCoord = [(-2, -2), (-2, -2), (-2, -2)]
    validInput = True
    for str in inputs:
        validInput *= bool(re.match(pattern, str))
    if validInput:
        logging.debug("Tri Inputs valid")
        a = float(astr)
        b = float(bstr)
        c = float(cstr)
        isTri = a < b + c
        isTri *= b < a + c
        isTri *= c < a + b
        if isTri:
            logging.debug("Tri valid")
            triTypeScore = (a == b) + (a == c) + (b == c)
            match triTypeScore:
                case 0:
                    triType = "Разносторонний"
                    logging.debug("Tri Разносторонний")
                case 1:
                    triType = "Равнобедренный"
                    logging.debug("Tri Равнобедренный")
                case 2:
                    logging.critical("Impossible Tritype")
                    raise ArithmeticError
                case 3:
                    triType = "Равносторонний"
                    logging.debug("Tri Равносторонний")
                case _:
                    logging.critical("Impossible Tritype")
                    raise ArithmeticError
            cx = int(((b**2) + (c**2) - (a**2))/(2 * c))
            cy = int(sqrt((b**2) - (cx**2)))
            triCoord[0] = (0, 0)
            triCoord[1] = (int(a), 0)
            triCoord[2] = (cx, cy)
            logging.debug(f"Tri Coords a: {triCoord[0]}\tb: {triCoord[1]}\tc: {triCoord[2]}\t")
        else:
            logging.warning("Tri invalid")
            triCoord = [(-1, -1), (-1, -1), (-1, -1)]
    else:
        logging.warning("tri inputs invalid")
        logging.info(f"Tri calculated. Type: {triType}\tCoords: {triCoord}")
    return triType, triCoord
