
# ==========================================
# JUGGLE AI - PAYMENT SUPPORT
# ==========================================

# Payment support information

payment_issues = {

    "failed": {
        "message": "Your payment may have failed due to a bank or network issue.",
        "solution": (
            "Please check your bank account or payment app. "
            "If money was deducted, wait 5–7 business days "
            "for the refund."
        )
    },

    "deducted": {
        "message": (
            "If money was deducted but your order was not confirmed, "
            "don't worry."
        ),
        "solution": (
            "The amount is generally refunded within 5–7 business days. "
            "Please keep your transaction ID for reference. "
            "If the refund is not received within this period, "
            "contact Juggle customer support."
        )
    },

    "duplicate": {
        "message": "If you were charged twice for one order,",
        "solution": (
            "please contact Juggle customer support with your Order ID "
            "and transaction details for further assistance."
        )
    }
}


# ==========================================
# PAYMENT SUPPORT FUNCTION
# ==========================================

def get_payment_support(query):

    query = query.lower().strip()

    # PAYMENT METHODS

    if any(word in query for word in [
        "payment method",
        "payment methods",
        "payment options",
        "upi",
        "credit card",
        "debit card",
        "online payment"
    ]):

        return {
            "message": "Here are the payment options at Juggle.",
            "solution": (
                "Cash on Delivery (COD) is available for eligible "
                "products and delivery locations. For other online "
                "payment options, please check the available methods "
                "during checkout."
            )
        }

    # GENERAL PAYMENT SUPPORT

    if "payment support" in query or "payment help" in query:

        return {
            "message": "I'm here to help with your payment issue!",
            "solution": (
                "Please tell me what happened with your payment. "
                "Was it failed, deducted without order confirmation, "
                "or charged twice?"
            )
        }

    # FAILED PAYMENT

    if any(word in query for word in [
        "fail", "unsuccessful", "declined"
    ]):

        return payment_issues["failed"]

    # MONEY DEDUCTED

    elif "deduct" in query:

        return payment_issues["deducted"]

    # DUPLICATE PAYMENT

    elif "twice" in query or "duplicate" in query:

        return payment_issues["duplicate"]

    # NO MATCH FOUND

    return None
