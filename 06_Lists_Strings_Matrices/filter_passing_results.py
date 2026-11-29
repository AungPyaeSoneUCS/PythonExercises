results = [["Smith", 69], ["Jackson", 90], ["Dubois", 30]]
for index in range(0, len(results)):
    if results[index][1] >= 50:
        print(results[index][0] + str(results[index][1]))