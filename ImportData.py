import os

import numpy as np
import csv

dataDict = {}

for fileIndex, file in enumerate(os.listdir('Data')):
    timeData = []
    gasData = []
    iodideData = []
    with open(f"Data/{file}") as csv_file:
        reader = csv.reader(csv_file, delimiter=',')
        indexTime = 0
        indexGas = 1
        indexHi = 3
        for i, row in enumerate(reader):
            if i != 0:
                timeData.append(float(row[indexTime]))
                gasData.append(float(row[indexGas]))
                iodideData.append(float(row[indexHi]))
            elif i == 0:
                for j, title in enumerate(row):
                   if title == "Time (seconds)":
                       indexTime = j
                   if title == "H2 [gas]":
                       indexGas = j
                   if title == "HI [gas]":
                       indexHi = j
    # timeData.pop(0)
    # gasData.pop(0)
    # iodideData.pop(0)
    dataDict.update({file: [timeData, gasData, iodideData]})
