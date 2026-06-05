class FinanceAgent:

    def fee_status(self):

        return {
            "total_fee": 50000,
            "paid": 35000,
            "balance": 15000
        }

    def emi_status(self):

        return {
            "next_emi": 5000,
            "due_date": "2026-07-10"
        }

    def scholarship_status(self):

        return {
            "approved": True,
            "amount": 10000
        }