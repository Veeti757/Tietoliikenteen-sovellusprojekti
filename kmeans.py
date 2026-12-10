import numpy as np
import matplotlib.pyplot as plt

cum = np.zeros((6,4))
etaisyys = np.zeros(6)
data = np.zeros((600,3))
data[0:100,:] = np.array([1800,1500,1500])
data[100:200,:] = np.array([1200,1500,1500])
data[200:300,:] = np.array([1500,1800,1500])
data[300:400,:] = np.array([1500,1200,1500])
data[400:500,:] = np.array([1500,1500,1800])
data[500:600,:] = np.array([1500,1500,1200])
data += 20*np.random.randn(600,3)

kp = np.random.randint(1200, 1800, size=(6,3))

def laskeE(p1, p2):
    dx = p1[0] - p2[0]
    dy = p1[1] - p2[1]
    dz = p1[2] - p2[2]
    sum = np.sqrt(dx**2 + dy**2 + dz**2)
    print(sum)
    return sum

for i in range(600):
    for j in range(6):
        etaisyys[j] = laskeE(data[i,:], kp[j,:])

    voittaja = np.argmin(etaisyys)
    cum[voittaja,3] =+ 1
    


#for i in range(6):


fig = plt.figure(figsize=(9,7))
ax = fig.add_subplot(111,projection='3d')
ax.scatter(data[:,0],data[:,1],data[:,2])
plt.show()