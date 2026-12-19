class ReceiptService:
    def __init__(self, store, quotes=None):
        self.store = store

    def receipt(self, number):
        item = self.store.get(number)
        return {"number": number, "service": item.service, "amount": item.amount}

class DispatchService:
    PRIORITY_SERVICES = frozenset({"express"})

    def lane(self, booking):
        return "priority" if booking.service in self.PRIORITY_SERVICES else "regular"