# Contract review: examples/supplier_agreement.txt

## Flags
- **AMBER** Auto-renews every 12 months - add to renewals calendar
- **AMBER** Long payment terms (90 days)
- **AMBER** Non-preferred governing law: New York
- **AMBER** Short termination notice (14 days): Either party may terminate this Agreement by giving 14 days' written notice to t
- **RED** Missing clause: confidentiality
- **RED** Personal data may leave the UK without a stated safeguard
- **RED** Unlimited liability

## Key terms found
- auto_renewal: {'renew_months': 12} - "The Supplier grants the Customer access to the learning analytics platform for an initial "
- termination: {'notice_days': 14} - "Either party may terminate this Agreement by giving 14 days' written notice to the other p"
- payment_terms: {'pay_days': 90} - "The Customer shall pay each valid invoice within 90 days of the date of the invoice."
- liability_cap: {'cap': 'unlimited'} - "Nothing in this agreement limits either party's liability, which shall be unlimited."
- data_protection:  - "Customer data containing personal information may be stored in data centres in the United "
- governing_law: {'law': 'New York'} - "This Agreement shall be governed by and construed in accordance with the laws of New York."

## Needs a human look (low confidence)
- (other? 0.29) SOFTWARE SUBSCRIPTION AGREEMENT (synthetic example)
- (auto_renewal? 0.32) Following the first year, this licence rolls over annually unless cancelled.

_Draft produced by a prototype to speed up first review. A lawyer makes the final call._ 

