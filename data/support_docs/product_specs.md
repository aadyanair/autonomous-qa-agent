# E-Shop Product Specifications

## Discount Codes
- Valid discount codes: SAVE10, SAVE15, SAVE20
- SAVE10: 10% discount on total order
- SAVE15: 15% discount on total order  
- SAVE20: 20% discount on total order
- Discount codes are case-insensitive
- Only one discount code can be applied per order
- Discount applies to subtotal before shipping
- Invalid codes show error message: "Invalid discount code"

## Shipping Methods
- Standard Shipping: Free (5-7 business days)
- Express Shipping: $10.00 (2-3 business days)
- Shipping costs are added after discount application
- Shipping method selection is required

## Cart Functionality
- Maximum 10 units per item
- Items can be removed from cart
- Cart should update total price in real-time
- Tax calculation: 8.5% on subtotal after discounts
- Minimum order value: $10.00

## Form Validation
- Email must be valid format (user@example.com)
- All fields marked as required must be filled
- Name field: minimum 2 characters
- Address field: minimum 10 characters
- Phone number must be 10 digits (if provided)
- Zip code must be 5 digits (if provided)

## Payment Process
- Credit Card and PayPal payment methods available
- Payment button text: "Pay Now"
- Successful payment shows: "Payment Successful!"
- Form must be valid before payment processing