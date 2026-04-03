# Weather Alert API Tests

API test automation project using Python, Pytest, and Requests.

---

## 🛠 Tech Stack

- Python
- Pytest
- Requests
- JSON Schema
- Pytest HTML Report
- GitHub Actions

---

## 📁 Project Structure

    src/
    ├── api/
    ├── schemas/
    ├── utils/

    tests/
    ├── test_alerts.py
    ├── test_points.py
    ├── test_forecast.py
    ├── test_negative.py
    ├── test_edge_cases.py

    data/
    .github/workflows/

---

## 🚀 How to Run

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    pytest

---

## 📊 Report

![Test Report](images/report.png)

---

## ✅ Coverage

**Positive**
- Alerts API
- Points API
- Forecast chain

**Negative**
- Invalid coordinates
- Invalid endpoint
- Invalid filters

**Edge Cases**
- Uncommon area values
- High precision coordinates

---

## ⚠️ Notes

- Uses public API → data may change  
- Tests validate structure and behavior  
