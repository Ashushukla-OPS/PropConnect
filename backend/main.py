"""
FastAPI backend for MP Welfare Risk Assessment System
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from analyzer import BeneficiaryAnalyzer
import os

app = FastAPI(title="MP Welfare Risk Assessment API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize analyzer
csv_path = os.path.join(os.path.dirname(__file__), "..", "data", "beneficiaries.csv")
analyzer = BeneficiaryAnalyzer(csv_path)

@app.get("/")
async def root():
    return {"message": "MP Welfare Risk Assessment API", "status": "active"}

@app.get("/analyze")
async def analyze_beneficiaries():
    """
    Analyze all beneficiaries and return risk assessment results
    """
    try:
        results = analyzer.analyze_all_beneficiaries()
        potential_savings = analyzer.get_high_risk_savings(results)
        
        return {
            "status": "success",
            "total_beneficiaries": len(results),
            "high_risk_count": len([r for r in results if r['risk_level'] == 'High']),
            "medium_risk_count": len([r for r in results if r['risk_level'] == 'Medium']),
            "low_risk_count": len([r for r in results if r['risk_level'] == 'Low']),
            "potential_annual_savings": potential_savings,
            "beneficiaries": results
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "MP Welfare Risk Assessment"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)