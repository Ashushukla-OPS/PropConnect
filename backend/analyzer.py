"""
Data analysis module for beneficiary risk assessment
"""

import csv
import os
from risk_logic import calculate_risk_score

class BeneficiaryAnalyzer:
    def __init__(self, csv_path):
        self.csv_path = csv_path
        self.beneficiaries = self._load_data()
        self.duplicate_info = self._calculate_duplicates()
    
    def _load_data(self):
        """Load beneficiary data from CSV"""
        beneficiaries = []
        with open(self.csv_path, 'r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert numeric fields
                row['age'] = int(row['age'])
                row['last_txn_months'] = int(row['last_txn_months'])
                row['monthly_amount'] = int(row['monthly_amount'])
                beneficiaries.append(row)
        return beneficiaries
    
    def _calculate_duplicates(self):
        """Calculate duplicate information for all beneficiaries"""
        duplicate_info = {}
        
        # Count occurrences
        bank_counts = {}
        mobile_counts = {}
        address_counts = {}
        
        for beneficiary in self.beneficiaries:
            bank = beneficiary['bank_last4']
            mobile = beneficiary['mobile']
            address = beneficiary['address_id']
            
            bank_counts[bank] = bank_counts.get(bank, 0) + 1
            mobile_counts[mobile] = mobile_counts.get(mobile, 0) + 1
            address_counts[address] = address_counts.get(address, 0) + 1
        
        # Determine duplicates for each beneficiary
        for beneficiary in self.beneficiaries:
            duplicate_info[beneficiary['beneficiary_id']] = {
                'duplicate_bank': bank_counts[beneficiary['bank_last4']] > 1,
                'duplicate_mobile': mobile_counts[beneficiary['mobile']] > 1,
                'address_count': address_counts[beneficiary['address_id']]
            }
        
        return duplicate_info
    
    def analyze_all_beneficiaries(self):
        """Analyze all beneficiaries and return results with risk scores"""
        results = []
        
        for beneficiary in self.beneficiaries:
            duplicate_info = self.duplicate_info[beneficiary['beneficiary_id']]
            
            risk_result = calculate_risk_score(beneficiary, duplicate_info)
            
            # Combine beneficiary data with risk assessment
            result = {**beneficiary, **risk_result}
            results.append(result)
        
        return results
    
    def get_high_risk_savings(self, results):
        """Calculate potential annual savings from high-risk beneficiaries"""
        high_risk_beneficiaries = [r for r in results if r['risk_level'] == 'High']
        total_monthly = sum(b['monthly_amount'] for b in high_risk_beneficiaries)
        return total_monthly * 12