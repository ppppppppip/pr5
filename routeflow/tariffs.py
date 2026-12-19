class TariffBook:
    def __init__(self):
        self.rates = {"north": 100, "south": 80}
        self.factors = {"standard": 1, "express": 2}

    def update(self, zone, rate):
        self.rates[zone] = rate

    def check(self, zone, weight, service):
        """Единственное место проверки входных данных."""
        if isinstance(weight, bool) or not isinstance(weight, int) or weight <= 0:
            raise ValueError("weight must be a positive integer")
        if zone not in self.rates:
            raise ValueError(f"unknown zone: {zone}")
        if service not in self.factors:
            raise ValueError(f"unknown service: {service}")

    def calculate(self, zone, weight, service):
        return self.rates[zone] * weight * self.factors[service]
