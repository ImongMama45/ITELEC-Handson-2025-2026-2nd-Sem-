# =============================================================================
# accounts/models.py
# =============================================================================
# This file defines the Account model — the brain of our bank system.
#
# OOP CONCEPTS DEMONSTRATED:
#   ✅ Encapsulation  → _balance is a "protected" field (don't touch directly)
#   ✅ Instance Methods → methods that belong to each Account object
#   ✅ Getter/Setter   → controlled read and write of _balance
#   ✅ Behavior Methods → deposit() and withdraw() control account logic
# =============================================================================

from django.db import models


class Account(models.Model):
    """
    Represents a bank account for a single person.

    OOP Note — Encapsulation:
        Encapsulation means hiding internal data and only allowing access
        through controlled methods (getters/setters). Here, `_balance` uses
        an underscore prefix as a convention to signal:
        "This field is protected — don't modify it directly from outside."
        Instead, always use get_balance() and set_balance().
    """

    # -------------------------------------------------------------------------
    # FIELDS (Database columns)
    # -------------------------------------------------------------------------

    name = models.CharField(
        max_length=100,
        help_text="Full name of the account holder"
    )

    # The underscore prefix (_balance) is a Python convention meaning:
    # "This is a protected attribute — interact via getter/setter methods only."
    _balance = models.FloatField(
        default=0.0,
        help_text="Current balance (protected — use get/set methods)"
    )

    # -------------------------------------------------------------------------
    # DJANGO REQUIRED: __str__
    # -------------------------------------------------------------------------

    def __str__(self):
        """
        What Django shows when you print an Account object.
        Example: print(account) → "Account(Juan | ₱1000.00)"
        """
        return f"Account({self.name} | ₱{self._balance:.2f})"

    # =========================================================================
    # GETTER & SETTER METHODS
    # Purpose: Controlled access to the protected _balance field.
    # =========================================================================

    def get_balance(self):
        """
        GETTER — Read the current balance safely.

        Why use a getter instead of accessing _balance directly?
          → We can add logic here later (e.g., logging, formatting)
            without changing code everywhere it's used.

        Returns:
            float: The current account balance.

        Usage:
            account.get_balance()  →  1000.0
        """
        return self._balance

    def set_balance(self, amount):
        """
        SETTER — Update the balance with validation.

        Why use a setter instead of setting _balance directly?
          → It prevents invalid values (like negatives) from being stored,
            keeping the data always in a valid state (Encapsulation!).

        Rules:
            - Amount must be >= 0
            - If valid, update _balance and save to database
            - If invalid, return an error message

        Args:
            amount (float): The new balance to set.

        Returns:
            str: Success or error message.

        Usage:
            account.set_balance(500)   →  "Balance updated to ₱500.00"
            account.set_balance(-100)  →  "Error: Balance cannot be negative."
        """
        if amount < 0:
            return "❌ Error: Balance cannot be negative."

        self._balance = amount
        self.save()   # Persist the change to SQLite database
        return f"✅ Balance updated to ₱{self._balance:.2f}"

    # =========================================================================
    # INSTANCE METHOD
    # Purpose: Display a human-readable summary of this account.
    # =========================================================================

    def display_info(self):
        """
        INSTANCE METHOD — Returns a formatted summary of the account.

        "Instance method" means this method belongs to a specific Account
        object and uses `self` to access that object's own data.

        Returns:
            str: A formatted account info string.

        Usage:
            account.display_info()
            →  "Account of Juan has balance ₱1000.00"
        """
        return f"Account of {self.name} has balance ₱{self._balance:.2f}"

    # =========================================================================
    # BEHAVIOR METHODS
    # Purpose: Define what an Account can DO — its actions/behaviors.
    # =========================================================================

    def deposit(self, amount):
        """
        BEHAVIOR METHOD — Add money to the account.

        Rules:
            - amount must be greater than 0
            - If valid: add to balance, save, return success message
            - If invalid: return error message (do NOT modify balance)

        Args:
            amount (float): The amount to deposit.

        Returns:
            str: Success or error message.

        Usage:
            account.deposit(500)   →  "✅ Deposited ₱500.00. New balance: ₱1500.00"
            account.deposit(-50)   →  "❌ Error: Deposit amount must be greater than 0."
            account.deposit(0)     →  "❌ Error: Deposit amount must be greater than 0."
        """
        # Guard clause: reject invalid deposit amounts immediately
        if amount <= 0:
            return "❌ Error: Deposit amount must be greater than 0."

        # Add the deposit amount to the current balance
        self._balance += amount

        # Save the updated balance to the database
        self.save()

        return (
            f"✅ Deposited ₱{amount:.2f}. "
            f"New balance: ₱{self._balance:.2f}"
        )

    def withdraw(self, amount):
        """
        BEHAVIOR METHOD — Remove money from the account.

        Rules:
            - amount must be greater than 0
            - amount must NOT exceed the current balance (no overdraft!)
            - If valid: subtract from balance, save, return success message
            - If invalid: return error message (do NOT modify balance)

        Args:
            amount (float): The amount to withdraw.

        Returns:
            str: Success or error message.

        Usage:
            account.withdraw(200)   →  "✅ Withdrew ₱200.00. New balance: ₱800.00"
            account.withdraw(9999)  →  "❌ Error: Insufficient funds. ..."
            account.withdraw(-50)   →  "❌ Error: Withdrawal amount must be greater than 0."
        """
        # Guard clause 1: reject zero or negative withdrawal amounts
        if amount <= 0:
            return "❌ Error: Withdrawal amount must be greater than 0."

        # Guard clause 2: prevent overdraft (spending more than you have)
        if amount > self._balance:
            return (
                f"❌ Error: Insufficient funds. "
                f"Tried to withdraw ₱{amount:.2f} "
                f"but balance is only ₱{self._balance:.2f}."
            )

        # Subtract the withdrawal amount from the current balance
        self._balance -= amount

        # Save the updated balance to the database
        self.save()

        return (
            f"✅ Withdrew ₱{amount:.2f}. "
            f"New balance: ₱{self._balance:.2f}"
        )

    # =========================================================================
    # META CLASS
    # =========================================================================

    class Meta:
        verbose_name = "Account"
        verbose_name_plural = "Accounts"
        ordering = ["name"]    # List accounts alphabetically by name