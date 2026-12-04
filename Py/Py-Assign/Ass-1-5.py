
import math

r = float(input("Enter the radius of spherical cap (r): "))
h = float(input("Enter the height of spherical cap (h): "))

volume = (math.pi / 6) * (3 * r**2 + h**2) * h

print("Volume of Spherical Cap =", volume)
