import numpy as np
import matplotlib.pyplot as plt

# 解决中文显示问题
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 生成 1*100 维随机矩阵 x
x = np.random.randn(100)

# 计算 y = x² + 3x - 1
y = x ** 2 + 3 * x - 1

# 绘制图像
plt.figure(figsize=(8, 5))
plt.plot(x, y, 'o-', label='y = x² + 3x - 1')
plt.title('二次函数图像')
plt.xlabel('x 值')
plt.ylabel('y 值')
plt.legend()
plt.grid(alpha=0.3)
plt.show()