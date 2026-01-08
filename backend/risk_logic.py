"""
Risk scoring logic for welfare beneficiary verification
"""

def calculate_risk_score(beneficiary_data, duplicate_info):
    """
    Calculate risk score based on rule-based logic
    
    Rules:
    - Age > 90 in working scheme → +30
    - last_txn_months > 12 → +25
    - Duplicate bank account → +20
    - Duplicate mobile → +15
    - Address with >2 beneficiaries → +10
    
    Cap at 100
    """
    score = 0
    reasons = []
    
    # Rule 1: Age > 90 in working schemes
    working_schemes = ['MNREGA', 'Scholarship']
    if beneficiary_data['age'] > 90 and beneficiary_data['scheme'] in working_schemes:
        score += 30
        reasons.append(f"Age {beneficiary_data['age']} in working scheme {beneficiary_data['scheme']}")
    
    # Rule 2: Transaction gap > 12 months
    if beneficiary_data['last_txn_months'] > 12:
        score += 25
        reasons.append(f"No transactions for {beneficiary_data['last_txn_months']} months")
    
    # Rule 3: Duplicate bank account
    if duplicate_info['duplicate_bank']:
        score += 20
        reasons.append(f"Bank account ending {beneficiary_data['bank_last4']} used by multiple beneficiaries")
    
    # Rule 4: Duplicate mobile
    if duplicate_info['duplicate_mobile']:
        score += 15
        reasons.append(f"Mobile number {beneficiary_data['mobile']} used by multiple beneficiaries")
    
    # Rule 5: Address with >2 beneficiaries
    if duplicate_info['address_count'] > 2:
        score += 10
        reasons.append(f"Address {beneficiary_data['address_id']} has {duplicate_info['address_count']} beneficiaries")
    
    # Cap at 100
    score = min(score, 100)
    
    # Determine risk level
    if score >= 50:
        risk_level = "High"
    elif score >= 25:
        risk_level = "Medium"
    else:
        risk_level = "Low"
    
    return {
        'risk_score': score,
        'risk_level': risk_level,
        'reasons': reasons
    }