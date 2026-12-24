from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"

def test_processed_files_exist():
    files = [
        "product_performance.csv",
        "customer_segmentation.csv",
        "department_performance.csv",
        "market_basket_analysis.csv"
    ]
    for file in files:
        assert (DATA_DIR / file).exists()

def test_product_performance():
    df = pd.read_csv(DATA_DIR / "product_performance.csv")
    assert not df.empty
    assert {"product_id", "product_name", "department", "total_purchases"}.issubset(df.columns)

def test_customer_segmentation():
    df = pd.read_csv(DATA_DIR / "customer_segmentation.csv")
    assert not df.empty
    assert {"customer_segment", "customer_count", "customer_percentage"}.issubset(df.columns)

def test_department_performance():
    df = pd.read_csv(DATA_DIR / "department_performance.csv")
    assert not df.empty
    assert {"department", "total_purchases"}.issubset(df.columns)

def test_market_basket_analysis():
    df = pd.read_csv(DATA_DIR / "market_basket_analysis.csv")
    assert not df.empty
    assert {"product_1", "product_2", "pair_count"}.issubset(df.columns)
