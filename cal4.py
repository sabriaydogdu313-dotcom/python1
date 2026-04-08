
loglar = ["INFO", "ERROR", "INFO", "WARN", "ERROR", "INFO"]

from collections import Counter

frekans = Counter(loglar)
print(frekans)