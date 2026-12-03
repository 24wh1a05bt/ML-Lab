from scipy.spatial import distance

x1, y1 = 1, 1
x2, y2 = 4, 5
print("Distance between points a = (1,1) and b = (4,5):", distance.euclidean((x1, y1), (x2, y2)))