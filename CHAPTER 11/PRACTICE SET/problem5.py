class Vector3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        return Vector3D(
            self.x + other.x,
            self.y + other.y,
            self.z + other.z
        )

    def __mul__(self, other):
        # Dot product
        return (self.x * other.x +
                self.y * other.y +
                self.z * other.z)

    def __str__(self):
        return f"{self.x}i + {self.y}j + {self.z}k"


# -------- Main Program --------
v1 = Vector3D(1, 2, 3)
v2 = Vector3D(4, 5, 6)

print("Vector v1:", v1)
print("Vector v2:", v2)

print("Sum of vectors:", v1 + v2)
print("Dot product:", v1 * v2)
