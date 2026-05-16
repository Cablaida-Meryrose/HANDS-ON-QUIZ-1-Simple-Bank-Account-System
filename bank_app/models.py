from django.db import models  # type: ignore


class Account(models.Model):
    name = models.CharField(max_length=100)
    _balance = models.FloatField(default=0)

    def display_info(self):
        """Return account holder and current balance."""
        return f"Account of {self.name} has balance {self._balance}"

    def deposit(self, amount):
        """Add money if amount > 0."""
        if amount > 0:
            self._balance += amount
            self.save()
        else:
            print("Deposit amount must be greater than 0")

    def withdraw(self, amount):
        """Deduct money if amount > 0 and <= balance."""
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
            self.save()
        else:
            print("Invalid withdrawal amount or insufficient funds")

    # Getter
    def get_balance(self):
        return self._balance

    # Setter (no negative values allowed)
    def set_balance(self, amount):
        if amount >= 0:
            self._balance = amount
            self.save()
        else:
            print("Balance cannot be negative. Value not updated.")

    def __str__(self):
        return self.display_info()
