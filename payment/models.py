from django.db import models

from account.models import User
from .choices import (
    PAYMENT_METHODS,
    PAYMENT_STATUS
)


class Discount(models.Model):
    amount = models.IntegerField(
        verbose_name="Discount Percent",
        help_text="Enter discount amount"
    )

    duration = models.DateTimeField(
        verbose_name="Valid Until",
        help_text="Discount validity duration"
    )

    create_date = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Create Date"
    )

    last_update = models.DateTimeField(
        auto_now=True,
        verbose_name="Last Update"
    )

    class Meta:
        verbose_name = "Discount"
        verbose_name_plural = "Discounts"

    def __str__(self):
        return f"{self.amount}% until {self.duration}"


class Payment(models.Model):
    payment_method = models.CharField(
        verbose_name="Payment Method",
        choices=PAYMENT_METHODS,
    )

    payment_status=models.CharField(
        verbose_name="Payment Status",
        choices=PAYMENT_STATUS,
    )

    amount = models.IntegerField(
        verbose_name="Amount",
        help_text="Amount of payment"
    )

    user = models.ForeignKey(
        User,
        verbose_name="User",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )

    payment_date = models.DateTimeField(
        verbose_name="Payment Date",
        help_text="Payment date",
        auto_now_add = True
    )

    last_update = models.DateTimeField(
        auto_now=True,
        verbose_name="Last Update"
    )

    class Meta:
        verbose_name = "Payment"
        verbose_name_plural = "Payments"

    def __str__(self):
        return f"{self.amount}% until {self.payment_date} by {self.user}"


class Transaction(models.Model):
    paymentID = models.ForeignKey(
        Payment,
        verbose_name="Payment ID",
        on_delete=models.CASCADE,
    )

    transaction_status = models.CharField(
        verbose_name="Transaction Status",
        choices=PAYMENT_STATUS,
    )

    transaction_date = models.DateTimeField(
        verbose_name="Transaction Date",
        help_text="Transaction date",
        auto_now_add = True
    )

    last_update = models.DateTimeField(
        auto_now=True,
        verbose_name="Last Update"
    )






