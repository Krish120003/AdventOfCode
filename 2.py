import math
import collections
from collections import Counter
import re
from tqdm import tqdm


TEST = """
rybryb
"""

PROD = """
vgovogorroggbbgoobovbrgbvggrbvoggbvorbvbvovvovorogbrvrvrogggogoggvggrgrrbgogbborbbgbbrbrorgvgrvgbggrrbrrvvggovogvgrborbobrbogovroogvggrgrorbrovrogroggbvgggbgoorrrbrvogvbvvoooogrvvvbbvggoroggrvbogrrvorvbrbovbgvborogrgrbgbggrrrrvvrrbgorgborbvgrvrrogrggrrggrbbbbvovrorrrrvbvorgrvogbvgoorbvggggrogobvbgvgvoogrgvoggbbvogogbrgggvbvovvvbvrogorvbrbrrrrvovggrrvogoggrovvgggggbrbbbvbvgbogobbvrgvobvbgvbbvvgorvgrgogoobgvrvbvggorrrogrrbgbvgooggggoogogbgrrvoorrvgvbrgorgggbgvgovrrvrbgvgrrrvgogrvrgobggvbrgbgrvoggggovogorovvvorrgrorvorbvvrrgbbrgbrggbvggbbrorggboggvrobvbrgoorgvgrrbrovgrgbrgrobbgvvgbbooogovogvgovrbrogvrrvoborggvrvrvvrrgvvggvgbvogggrvgoogvrgrvrroggbrgvgbgorbgorrgbbvgbbbgovrvvgorrbvgvbvovvoovvgvgggbooovrvrrrgogbbogbgogrbrbbgrvbbrbvbgvrbgobgrobgggggorgggrrgoggrgrgvrrbgbobggbvrbrbggrogrborvvvbrbbrogrrggrovgrgvovgvorrrogobgogrvogvrgrgvovrgvgrrrrgobgvrvrbbgrgoorgrgbggrrobbgborbogbbvrvobgbbggbggogorrgoovoggobgggvvovbrogggvbgogobobgvbgbgogrvvbrgvrgrgbovbogrobogbogoogorbrgbrrbrrgroogggrbbggrbbggvborgroogrvrgvovvvooobbggrogvobogvgobooogoooggrogooggvvborogrgbbooorgvgovb
"""

x = TEST
x = PROD
x = x.strip("\n")

# Data in differnt formats for quick access
text = x
lines = x.split("\n")
grid = [list(line) for line in lines]


best_result = 0
from itertools import permutations
order = list('roygbv')
for orderings in permutations(order):

    m = {k:i for i,k in enumerate(orderings)}

    result = 0
    order = list('roygbv')
    i = 0
    for instruction in sorted(list(x),key=m.get):
        color_is_at = order.index(instruction)
        if instruction == order[i]:
            i += 1
            result += 1
        if i > color_is_at:
            result += len(order) - i
            result += color_is_at
        else:
            result += color_is_at - i
        i = color_is_at
        # print(i, color_is_at)

        # print(instruction, color_is_at, i)

    best_result = max(best_result, result)
    print(best_result)


print(best_result)
