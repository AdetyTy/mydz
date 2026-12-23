# __str__ задаёт человекочитаемое представление объекта и вызывается функциями str() и print().
# __repr__ задаёт однозначное представление для разработчиков, по возможности позволяющее восстановить объект,
# и используется в интерактивной консоли и при выводе контейнеров. Если __str__ не определён, используется __repr__.


class Poly:
    def __init__(self, coeffs):
        self.coeffs = list(coeffs)
        self._trim()

    def _trim(self):
        while len(self.coeffs) > 1 and self.coeffs[-1] == 0:
            self.coeffs.pop()
        if not self.coeffs:
            self.coeffs = [0]

    def __len__(self):
        return len(self.coeffs) - 1

    def __getitem__(self, index):
        if 0 <= index < len(self.coeffs):
            return self.coeffs[index]
        return 0

    def __setitem__(self, index, value):
        while len(self.coeffs) <= index:
            self.coeffs.append(0)
        self.coeffs[index] = value
        self._trim()

    def __add__(self, other):
        size = max(len(self.coeffs), len(other.coeffs))
        result = []
        for i in range(size):
            a = self.coeffs[i] if i < len(self.coeffs) else 0
            b = other.coeffs[i] if i < len(other.coeffs) else 0
            result.append(a + b)
        return Poly(result)

    def __sub__(self, other):
        size = max(len(self.coeffs), len(other.coeffs))
        result = []
        for i in range(size):
            a = self.coeffs[i] if i < len(self.coeffs) else 0
            b = other.coeffs[i] if i < len(other.coeffs) else 0
            result.append(a - b)
        return Poly(result)

    def __iadd__(self, other):
        result = self + other
        self.coeffs = result.coeffs
        return self

    def __isub__(self, other):
        result = self - other
        self.coeffs = result.coeffs
        return self

    def __mul__(self, scalar):
        return Poly([coeff * scalar for coeff in self.coeffs])

    def __rmul__(self, scalar):
        return self * scalar

    def __imul__(self, scalar):
        result = self * scalar
        self.coeffs = result.coeffs
        return self

    def __matmul__(self, other):
        result = [0] * (len(self.coeffs) + len(other.coeffs) - 1)
        for i, a in enumerate(self.coeffs):
            for j, b in enumerate(other.coeffs):
                result[i + j] += a * b
        return Poly(result)

    def __imatmul__(self, other):
        result = self @ other
        self.coeffs = result.coeffs
        return self

    def _compare(self, other):
        if len(self) != len(other):
            return -1 if len(self) < len(other) else 1
        for a, b in zip(reversed(self.coeffs), reversed(other.coeffs)):
            if a != b:
                return -1 if a < b else 1
        return 0

    def __eq__(self, other):
        if not isinstance(other, Poly):
            return NotImplemented
        return self.coeffs == other.coeffs

    def __hash__(self):
        return hash(tuple(self.coeffs))

    def __ne__(self, other):
        if not isinstance(other, Poly):
            return NotImplemented
        return self.coeffs != other.coeffs

    def __lt__(self, other):
        if not isinstance(other, Poly):
            return NotImplemented
        return self._compare(other) < 0

    def __le__(self, other):
        if not isinstance(other, Poly):
            return NotImplemented
        return self._compare(other) <= 0

    def __gt__(self, other):
        if not isinstance(other, Poly):
            return NotImplemented
        return self._compare(other) > 0

    def __ge__(self, other):
        if not isinstance(other, Poly):
            return NotImplemented
        return self._compare(other) >= 0

    def __str__(self):
        parts = []
        for degree, coeff in enumerate(self.coeffs):
            if coeff == 0:
                continue
            if degree == 0:
                parts.append(f"{coeff}")
            elif degree == 1:
                parts.append(f"{coeff}x")
            else:
                parts.append(f"{coeff}x^{degree}")
        if not parts:
            return "0"
        return " + ".join(parts)

    def __repr__(self):
        return f"Poly({self.coeffs})"
