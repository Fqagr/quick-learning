import time
from statistics import median
import numpy as np

h, k, c, m = 0.01, 4.0, 0.4, 1.0
steps = 200

def scalar(x0):
    end = []
    for x in x0.tolist():
        v = 0.0
        for _ in range(steps):
            v += h * (-k*x - c*v) / m
            x += h * v
        end.append((x, v))
    return np.array(end)

def batch(x0):
    x, v = x0.copy(), np.zeros_like(x0)
    for _ in range(steps):
        v += h * (-k*x - c*v) / m
        x += h * v
    return np.column_stack((x, v))

def measure(fn, x0):
    samples = []
    for _ in range(7):
        start = time.perf_counter()
        fn(x0)
        samples.append(time.perf_counter() - start)
    return median(samples)


def main():
    print("车辆数  逐车ms  整批ms  耗时比  整批每秒车辆步数  最大绝对差")
    for n in (1, 32, 1024):
        x0 = np.linspace(1.0, 2.0, n)
        a, b = scalar(x0), batch(x0)  # 同时预热
        assert a.shape == b.shape == (n, 2)
        np.testing.assert_allclose(a, b, rtol=1e-10, atol=1e-12)
        t1, t2 = measure(scalar, x0), measure(batch, x0)
        print(n, round(1000*t1, 3), round(1000*t2, 3),
              round(t1/t2, 2), round(n*steps/t2), np.max(np.abs(a-b)))


if __name__ == "__main__":
    main()
