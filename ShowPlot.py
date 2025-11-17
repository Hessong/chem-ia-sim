import numpy as np
from ImportData import dataDict as dataDict
import matplotlib.pyplot as plt
import Trendline as trendline


files = dataDict.keys()
figure, axis = plt.subplots(2, 3)

for i, file in enumerate(files):
    data = dataDict.get(file)
    t = data[0]
    h2_conc = data[1]
    hi_conc = data[2]

    recip_conc = []
    for each in h2_conc:
        recip_conc.append(each ** -1)

    popt = trendline.find_coefficients(t, recip_conc)

    t_linespace = np.linspace(min(t), max(t), 100)
    recip_linespace = trendline.fit_func(t_linespace, popt[0], popt[1])

    k = popt[0]

    b = i % 3
    a = i // 3

    axis[a, b].scatter(t, recip_conc)
    axis[a, b].plot(t_linespace, recip_linespace)



plt.show()