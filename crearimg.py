import numpy as np
import matplotlib.pyplot as plt


a = 255 - np.array([[255, 250, 255],
                    [255,   0, 255],
                    [255, 250, 255],
                    [255,   0, 255]])
print("A:")
print(a)
print(a.shape)

plt.figure(figsize=(5,5))
plt.imshow(a, cmap='gray', vmin=0, vmax=255)
plt.axis('off')
plt.show(block=False)


T = 255-np.array([[0,   0,   0],
                    [255, 0, 255],
                    [0,   0,   0],
                    [255, 0, 255]])
print("\nT:")
print(T)
print(T.shape)

plt.figure(figsize=(5,5))
plt.imshow(T, cmap='gray', vmin=0, vmax=255)
plt.axis('off')
plt.show(block=False)

