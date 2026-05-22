import stripe
from src.config.settings import settings

# Initialize Stripe API Key if available
if hasattr(settings, 'STRIPE_API_KEY') and settings.STRIPE_API_KEY:
    stripe.api_key = settings.STRIPE_API_KEY
else:
    stripe.api_key = "sk_test_mock_key"

class PaymentService:
    @staticmethod
    def create_checkout_session(product_name: str, amount: int, currency: str = "usd", success_url: str = "http://localhost/success", cancel_url: str = "http://localhost/cancel"):
        try:
            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': currency,
                        'product_data': {
                            'name': product_name,
                        },
                        'unit_amount': amount,
                    },
                    'quantity': 1,
                }],
                mode='payment',
                success_url=success_url,
                cancel_url=cancel_url,
            )
            return session.url
        except Exception as e:
            # Handle stripe errors gracefully
            return str(e)

payment_service = PaymentService()
