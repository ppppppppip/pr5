class QuoteService:
    def __init__(self, tariffs):
        self.tariffs = tariffs

    def quote(self, zone, weight, service):
        return self.tariffs.calculate(zone, weight, service)

    def refresh(self):
        """Оставлено для совместимости: кэша больше нет."""
