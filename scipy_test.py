import numpy as np
from scipy import stats as sp

a = np.array([95, 80, 68, 90, 85, 90, 75, 88, 92, 78])

import numpy as np
from scipy import stats as sp

a = np.array([95, 80, 68, 90, 85, 90, 75, 88, 92, 78])

print("Total sum of the array:", np.sum(a))
print("Mean:", sp.tmean(a))
print("Median:", sp.scoreatpercentile(a, 50))
print("Mode:", sp.mode(a))
print("Standard deviation:", sp.tstd(a))