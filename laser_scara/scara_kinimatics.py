import matplotlib.pyplot as plt
import math

l1 = 12 #length of arm 1
l2 = 8 #length of arm 2
l1_2 = math.pow(l1, 2)
l2_2 = math.pow(l2, 2)

wx = float(input('Point X'))
wy = float(input('Point Y'))
wx_2 = math.pow(wx, 2)
wy_2 = math.pow(wy, 2)

lw = math.sqrt(wx_2 + wy_2)
lw_2 = math.pow(lw, 2)

# angles used to find joint angles
g2 = math.acos((lw_2-l1_2-l2_2)/(-2*l1*l2))
g1 = math.acos((l2_2-lw_2-l1_2)/(-2*lw*l1))
beta = math.atan2(wy, wx)

print('G1 = ' + str(g1) + '\n')
print('G2 = ' + str(g2) + '\n')
print('beta = ' + str(beta) + '\n')

a2 = math.radians(180) - g2
a1 = beta - g1

print('a1 = ' + str(a1) + '\n')
print('a2 = ' + str(a2) + '\n')

p2x = l1*math.cos(a1)   # x value of the "elbow joint"
p2y = l1*math.sin(a1)   # y value of the "elbow joint"

p3x = p2x + l2*math.cos(a1+a2) #x value of the end (should match wx)
p3y = p2y + l2*math.sin(a1+a2) #y value of the end (should match wy)

pltx1 = [0, p2x]
plty1 = [0, p2y]

pltx2 = [p2x, p3x]
plty2 = [p2y, p3y]

plt.plot(pltx1,plty1,color='blue')
plt.plot(pltx2,plty2,color='red')

plt.show()