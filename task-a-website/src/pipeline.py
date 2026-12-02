
from pathlib import Path
import argparse
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"
SEED = 42

MENU_ROWS = [
    ("KBL-SAYAP", "Paket Nasi Kebuli Sayap", "Paket Nasi Kebuli", "Kebuli", "Sayap", 19000, "Gambar menu mencantumkan free ice tea/mineral; syarat perlu konfirmasi."),
    ("KBL-DADA-ATAS", "Paket Nasi Kebuli Dada/Paha Atas", "Paket Nasi Kebuli", "Kebuli", "Dada/Paha Atas", 23000, "Gambar menu mencantumkan free ice tea/mineral; syarat perlu konfirmasi."),
    ("KBL-PAHA-BAWAH", "Paket Nasi Kebuli Paha Bawah", "Paket Nasi Kebuli", "Kebuli", "Paha Bawah", 21000, "Gambar menu mencantumkan free ice tea/mineral; syarat perlu konfirmasi."),
    ("KBL-NASI", "Nasi Kebuli Saja", "Nasi", "Kebuli", "Tanpa ayam", 8000, "Harga mengikuti gambar menu."),
    ("KBL-KULIT", "Kulit", "Kulit Ayam", "Kebuli", "Kulit", 15000, "Harga mengikuti gambar menu."),
    ("PUTIH-SAYAP", "Paket Nasi Putih Sayap", "Paket Nasi Putih", "Putih", "Sayap", 14000, "Gambar menu mencantumkan free ice tea/mineral; syarat perlu konfirmasi."),
    ("PUTIH-DADA-ATAS", "Paket Nasi Putih Dada/Paha Atas", "Paket Nasi Putih", "Putih", "Dada/Paha Atas", 18000, "Gambar menu mencantumkan free ice tea/mineral; syarat perlu konfirmasi."),
    ("PUTIH-PAHA-BAWAH", "Paket Nasi Putih Paha Bawah", "Paket Nasi Putih", "Putih", "Paha Bawah", 16000, "Gambar menu mencantumkan free ice tea/mineral; syarat perlu konfirmasi."),
    ("PUTIH-NASI", "Nasi Putih Saja", "Nasi", "Putih", "Tanpa ayam", 4000, "Harga mengikuti gambar menu."),
    ("PUTIH-KULIT", "Kulit", "Kulit Ayam", "Putih", "Kulit", 10000, "Harga mengikuti gambar menu.")
]
ADDON_ROWS = [
    ("ADD-GARLIC", "Garlic", "Saus/Topping", 5000),
    ("ADD-TARTAR", "Tar-tar", "Saus/Topping", 5000),
    ("ADD-CHEESE", "Cheese", "Saus/Topping", 4000),
    ("ADD-GEPREK", "Sambal Geprek", "Saus/Topping", 4000),
    ("ADD-HIJAU", "Sambal Hijau", "Saus/Topping", 5000),
    ("ADD-SUSU-KURMA", "Susu Kurma", "Minuman", 12000)
]

def build_catalogs():
    """Load canonical menu and add-on catalogs from data-science/shared/."""
    shared_dir = ROOT.parent / "shared"
    menu_path = shared_dir / "menu_catalog.csv"
    addon_path = shared_dir / "addon_catalog.csv"
    if not menu_path.exists() or not addon_path.exists():
        raise FileNotFoundError(
            "Shared catalog files are missing. Expected menu_catalog.csv and addon_catalog.csv "
            "inside data-science/shared/."
        )
    menu = pd.read_csv(menu_path)
    addons = pd.read_csv(addon_path)
    return menu, addons

def generate_raw_data(n_orders=1200, seed=SEED):
    """Generate transparent synthetic order data for development and dashboard demonstration."""
    rng = np.random.default_rng(seed)
    RAW.mkdir(parents=True, exist_ok=True)
    menu, addons = build_catalogs()
    menu.to_csv(RAW / "menu_catalog_raw.csv", index=False)
    addons.to_csv(RAW / "addon_catalog_raw.csv", index=False)

    product_ids = menu["menu_id"].tolist()
    product_prices = dict(zip(menu["menu_id"], menu["price"]))
    product_weights = np.array([0.15, 0.08, 0.10, 0.03, 0.05, 0.19, 0.10, 0.12, 0.06, 0.12], dtype=float)
    product_weights = product_weights / product_weights.sum()
    addon_ids = addons["addon_id"].tolist()
    addon_prices = dict(zip(addons["addon_id"], addons["price"]))
    addon_weights = np.array([0.17, 0.15, 0.13, 0.20, 0.20, 0.15])

    orders, items, order_addons = [], [], []
    start = pd.Timestamp("2026-11-01 10:00:00")
    end = pd.Timestamp("2026-11-30 21:00:00")
    total_seconds = int((end - start).total_seconds())

    for i in range(1, n_orders + 1):
        order_id = f"ABT-SYN-{i:05d}"
        order_dt = start + pd.to_timedelta(int(rng.integers(0, total_seconds)), unit="s")
        source = rng.choice(["online", "offline"], p=[0.62, 0.38])
        if source == "online":
            payment_method = rng.choice(["QRIS", "Tunai"], p=[0.96, 0.04])
            fulfillment = rng.choice(["Diambil di outlet", "Kurir"], p=[0.30, 0.70])
        else:
            payment_method = rng.choice(["QRIS", "Tunai"], p=[0.58, 0.42])
            fulfillment = "Diambil di outlet"

        payment_status = rng.choice(
            ["Dibayar", "Menunggu pembayaran", "Gagal"],
            p=[0.85, 0.10, 0.05]
        )
        if payment_status == "Menunggu pembayaran":
            order_status = "Menunggu pembayaran"
        elif payment_status == "Gagal":
            order_status = "Dibatalkan"
        else:
            order_status = rng.choice(
                ["Dibayar", "Diproses", "Siap diambil/diserahkan ke kurir", "Selesai"],
                p=[0.08, 0.20, 0.17, 0.55]
            )

        n_lines = int(rng.choice([1, 2, 3], p=[0.62, 0.29, 0.09]))
        chosen_products = rng.choice(product_ids, size=n_lines, replace=False, p=product_weights)
        item_subtotal = 0
        total_qty = 0
        for j, pid in enumerate(chosen_products, start=1):
            qty = int(rng.choice([1, 2, 3], p=[0.78, 0.19, 0.03]))
            unit_price = int(product_prices[pid])
            line_total = qty * unit_price
            item_subtotal += line_total
            total_qty += qty
            items.append({
                "order_item_id": f"{order_id}-ITM-{j:02d}",
                "order_id": order_id,
                "menu_id": pid,
                "quantity": qty,
                "unit_price": unit_price,
                "line_total": line_total
            })

        n_addons = int(rng.choice([0, 1, 2], p=[0.55, 0.32, 0.13]))
        addon_subtotal = 0
        if n_addons:
            chosen_addons = rng.choice(addon_ids, size=n_addons, replace=False, p=addon_weights)
            for j, aid in enumerate(chosen_addons, start=1):
                qty = 1
                unit_price = int(addon_prices[aid])
                line_total = qty * unit_price
                addon_subtotal += line_total
                order_addons.append({
                    "order_addon_id": f"{order_id}-ADD-{j:02d}",
                    "order_id": order_id,
                    "addon_id": aid,
                    "quantity": qty,
                    "unit_price": unit_price,
                    "line_total": line_total
                })

        orders.append({
            "order_id": order_id,
            "order_datetime": order_dt.strftime("%Y-%m-%d %H:%M:%S"),
            "customer_ref": f"CUS-SYN-{int(rng.integers(1, 501)):04d}",
            "order_source": source,
            "payment_method": payment_method,
            "payment_status": payment_status,
            "order_status": order_status,
            "fulfillment_method": fulfillment,
            "total_items": total_qty,
            "items_subtotal": item_subtotal,
            "addons_subtotal": addon_subtotal,
            "total_amount": item_subtotal + addon_subtotal,
            "data_origin": "synthetic"
        })

    orders_df = pd.DataFrame(orders)
    items_df = pd.DataFrame(items)
    addons_df = pd.DataFrame(order_addons)

    # Controlled quality issues for demonstrating the assessing and cleaning stages.
    # These are artificial QA fixtures, not actual UMKM records.
    if len(orders_df) > 10:
        orders_df.loc[5, "order_source"] = None
        orders_df.loc[7, "order_status"] = " diprosess "
        orders_df.loc[9, "total_amount"] = int(orders_df.loc[9, "total_amount"]) + 1000
        orders_df = pd.concat([orders_df, orders_df.iloc[[0]]], ignore_index=True)

    if len(items_df) > 10:
        items_df = pd.concat([items_df, items_df.iloc[[0]]], ignore_index=True)
        bad_row = items_df.iloc[[1]].copy()
        bad_row.loc[:, "order_item_id"] = "QA-ZERO-QUANTITY"
        bad_row.loc[:, "quantity"] = 0
        bad_row.loc[:, "line_total"] = 0
        items_df = pd.concat([items_df, bad_row], ignore_index=True)

    orders_df.to_csv(RAW / "orders_raw.csv", index=False)
    items_df.to_csv(RAW / "order_items_raw.csv", index=False)
    addons_df.to_csv(RAW / "order_addons_raw.csv", index=False)
    return {
        "orders": orders_df,
        "order_items": items_df,
        "order_addons": addons_df,
        "menu": menu,
        "addons": addons
    }

def assess_data():
    RAW.mkdir(parents=True, exist_ok=True)
    files = {
        "orders": RAW / "orders_raw.csv",
        "order_items": RAW / "order_items_raw.csv",
        "order_addons": RAW / "order_addons_raw.csv",
        "menu": RAW / "menu_catalog_raw.csv",
        "addon_catalog": RAW / "addon_catalog_raw.csv"
    }
    rows = []
    for name, path in files.items():
        if not path.exists():
            raise FileNotFoundError(f"{path} belum ada. Jalankan generate_raw_data() terlebih dahulu.")
        df = pd.read_csv(path)
        rows.append({
            "dataset": name,
            "row_count": len(df),
            "column_count": len(df.columns),
            "missing_cells": int(df.isna().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum()),
            "duplicate_primary_key": int(df.iloc[:, 0].duplicated().sum()),
            "columns": ", ".join(df.columns)
        })
    report = pd.DataFrame(rows)
    REPORTS.mkdir(parents=True, exist_ok=True)
    report.to_csv(REPORTS / "data_assessment_summary.csv", index=False)
    return report

def clean_data():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    orders = pd.read_csv(RAW / "orders_raw.csv")
    items = pd.read_csv(RAW / "order_items_raw.csv")
    order_addons = pd.read_csv(RAW / "order_addons_raw.csv")
    menu = pd.read_csv(RAW / "menu_catalog_raw.csv")
    addon_catalog = pd.read_csv(RAW / "addon_catalog_raw.csv")

    log = []

    before = len(orders)
    orders = orders.drop_duplicates(subset=["order_id"], keep="first").copy()
    log.append({"dataset": "orders", "action": "Hapus duplikasi order_id", "rows_affected": before-len(orders)})

    orders["order_source"] = orders["order_source"].fillna("Tidak diketahui").astype(str).str.strip().str.lower()
    orders["order_source"] = orders["order_source"].replace({"": "Tidak diketahui"})
    orders["order_source"] = orders["order_source"].replace({"online": "Online", "offline": "Offline", "tidak diketahui": "Tidak diketahui"})
    log.append({"dataset": "orders", "action": "Standarisasi order_source dan isi nilai kosong dengan 'Tidak diketahui'", "rows_affected": int((orders["order_source"] == "Tidak diketahui").sum())})

    orders["order_status"] = orders["order_status"].fillna("Perlu ditinjau").astype(str).str.strip()
    status_map = {
        "diprosess": "Diproses",
        "Diprosess": "Diproses",
        "menunggu pembayaran": "Menunggu pembayaran",
        "dibayar": "Dibayar",
        "diproses": "Diproses",
        "siap diambil/diserahkan ke kurir": "Siap diambil/diserahkan ke kurir",
        "selesai": "Selesai",
        "dibatalkan": "Dibatalkan"
    }
    orders["order_status"] = orders["order_status"].apply(lambda x: status_map.get(x.lower(), x))
    log.append({"dataset": "orders", "action": "Normalisasi ejaan dan kapitalisasi order_status", "rows_affected": 1})

    before = len(items)
    items = items.drop_duplicates(subset=["order_item_id"], keep="first").copy()
    log.append({"dataset": "order_items", "action": "Hapus duplikasi order_item_id", "rows_affected": before-len(items)})

    items["quantity"] = pd.to_numeric(items["quantity"], errors="coerce")
    invalid_qty = items["quantity"].isna() | (items["quantity"] <= 0)
    removed_qty = int(invalid_qty.sum())
    items = items.loc[~invalid_qty].copy()
    log.append({"dataset": "order_items", "action": "Hapus baris dengan quantity kosong atau <= 0", "rows_affected": removed_qty})

    items["quantity"] = items["quantity"].astype(int)
    items["unit_price"] = pd.to_numeric(items["unit_price"], errors="coerce")
    items = items.merge(menu[["menu_id", "price"]].rename(columns={"price": "catalog_price"}), on="menu_id", how="left")
    items["unit_price"] = items["catalog_price"].fillna(items["unit_price"]).astype(int)
    items["line_total"] = items["quantity"] * items["unit_price"]
    items = items.drop(columns=["catalog_price"])

    order_addons = order_addons.drop_duplicates(subset=["order_addon_id"], keep="first").copy()
    order_addons["quantity"] = pd.to_numeric(order_addons["quantity"], errors="coerce")
    order_addons = order_addons.loc[order_addons["quantity"].notna() & (order_addons["quantity"] > 0)].copy()
    order_addons["quantity"] = order_addons["quantity"].astype(int)
    order_addons = order_addons.merge(addon_catalog[["addon_id", "price"]].rename(columns={"price": "catalog_price"}), on="addon_id", how="left")
    order_addons["unit_price"] = order_addons["catalog_price"].fillna(order_addons["unit_price"]).astype(int)
    order_addons["line_total"] = order_addons["quantity"] * order_addons["unit_price"]
    order_addons = order_addons.drop(columns=["catalog_price"])

    item_totals = items.groupby("order_id").agg(
        items_subtotal=("line_total", "sum"),
        total_items=("quantity", "sum")
    ).reset_index()
    addon_totals = order_addons.groupby("order_id").agg(
        addons_subtotal=("line_total", "sum")
    ).reset_index()

    orders = orders.drop(columns=["items_subtotal", "addons_subtotal", "total_amount", "total_items"], errors="ignore")
    orders = orders.merge(item_totals, on="order_id", how="left")
    orders = orders.merge(addon_totals, on="order_id", how="left")
    orders["items_subtotal"] = orders["items_subtotal"].fillna(0).astype(int)
    orders["addons_subtotal"] = orders["addons_subtotal"].fillna(0).astype(int)
    orders["total_items"] = orders["total_items"].fillna(0).astype(int)
    orders["total_amount"] = orders["items_subtotal"] + orders["addons_subtotal"]
    orders["order_datetime"] = pd.to_datetime(orders["order_datetime"], errors="coerce")
    orders = orders.sort_values("order_datetime").reset_index(drop=True)
    orders["data_origin"] = "synthetic"

    # Add explicit synthetic labels to all generated transaction tables.
    items["data_origin"] = "synthetic"
    order_addons["data_origin"] = "synthetic"

    menu.to_csv(PROCESSED / "menu_catalog.csv", index=False)
    addon_catalog.to_csv(PROCESSED / "addon_catalog.csv", index=False)
    orders.to_csv(PROCESSED / "orders_clean.csv", index=False)
    items.to_csv(PROCESSED / "order_items_clean.csv", index=False)
    order_addons.to_csv(PROCESSED / "order_addons_clean.csv", index=False)

    cleaning_log = pd.DataFrame(log)
    cleaning_log.to_csv(REPORTS / "cleaning_log.csv", index=False)
    return orders, items, order_addons, cleaning_log

def validate_data():
    orders = pd.read_csv(PROCESSED / "orders_clean.csv", parse_dates=["order_datetime"])
    items = pd.read_csv(PROCESSED / "order_items_clean.csv")
    addons = pd.read_csv(PROCESSED / "order_addons_clean.csv")
    menu = pd.read_csv(PROCESSED / "menu_catalog.csv")
    addon_catalog = pd.read_csv(PROCESSED / "addon_catalog.csv")

    item_sums = items.groupby("order_id")["line_total"].sum()
    addon_sums = addons.groupby("order_id")["line_total"].sum()
    expected = orders["order_id"].map(item_sums).fillna(0) + orders["order_id"].map(addon_sums).fillna(0)

    checks = [
        ("order_id unik", orders["order_id"].is_unique, len(orders), "Tidak ada order_id duplikat."),
        ("order_item_id unik", items["order_item_id"].is_unique, len(items), "Tidak ada order_item_id duplikat."),
        ("order_addon_id unik", addons["order_addon_id"].is_unique, len(addons), "Tidak ada order_addon_id duplikat."),
        ("quantity item positif", bool((items["quantity"] > 0).all()), len(items), "Seluruh quantity item > 0."),
        ("quantity add-on positif", bool((addons["quantity"] > 0).all()) if len(addons) else True, len(addons), "Seluruh quantity add-on > 0."),
        ("FK order item valid", bool(items["order_id"].isin(orders["order_id"]).all()), len(items), "Semua order_id pada detail item tersedia di orders."),
        ("FK menu valid", bool(items["menu_id"].isin(menu["menu_id"]).all()), len(items), "Semua menu_id pada detail item tersedia di katalog."),
        ("FK add-on valid", bool(addons["addon_id"].isin(addon_catalog["addon_id"]).all()) if len(addons) else True, len(addons), "Semua addon_id tersedia di katalog."),
        ("FK order add-on valid", bool(addons["order_id"].isin(orders["order_id"]).all()) if len(addons) else True, len(addons), "Semua order_id pada detail add-on tersedia di orders."),
        ("Payment status valid", bool(orders["payment_status"].isin(["Dibayar", "Menunggu pembayaran", "Gagal"]).all()), len(orders), "Status pembayaran berada dalam daftar nilai yang diizinkan."),
        ("Order status valid", bool(orders["order_status"].isin(["Menunggu pembayaran", "Dibatalkan", "Dibayar", "Diproses", "Siap diambil/diserahkan ke kurir", "Selesai"]).all()), len(orders), "Status pesanan berada dalam daftar nilai yang diizinkan."),
        ("Total order konsisten", bool(np.allclose(orders["total_amount"], expected)), len(orders), "Total order sama dengan subtotal item + subtotal add-on."),
        ("Tanggal order valid", bool(orders["order_datetime"].notna().all()), len(orders), "Seluruh tanggal dapat dibaca."),
        ("Harga menu positif", bool((menu["price"] > 0).all()), len(menu), "Seluruh harga katalog bernilai positif."),
        ("Sumber pesanan terstandar", bool(orders["order_source"].isin(["Online", "Offline", "Tidak diketahui"]).all()), len(orders), "Nilai sumber pesanan sesuai daftar yang diizinkan."),
    ]
    report = pd.DataFrame(checks, columns=["validation_rule", "passed", "records_checked", "notes"])
    report["status"] = np.where(report["passed"], "PASS", "CHECK")
    REPORTS.mkdir(parents=True, exist_ok=True)
    report.to_csv(REPORTS / "validation_report.csv", index=False)
    return report

def create_analysis_outputs():
    orders = pd.read_csv(PROCESSED / "orders_clean.csv", parse_dates=["order_datetime"])
    items = pd.read_csv(PROCESSED / "order_items_clean.csv")
    menu = pd.read_csv(PROCESSED / "menu_catalog.csv")

    by_source = orders.groupby("order_source", dropna=False).agg(
        order_count=("order_id", "nunique"),
        order_value=("total_amount", "sum")
    ).reset_index()
    by_source.to_csv(REPORTS / "orders_by_source.csv", index=False)

    by_status = orders.groupby("order_status").agg(
        order_count=("order_id", "nunique"),
        order_value=("total_amount", "sum")
    ).reset_index()
    by_status.to_csv(REPORTS / "orders_by_status.csv", index=False)

    top_products = items.merge(menu[["menu_id", "menu_name", "menu_category"]], on="menu_id", how="left")
    top_products = top_products.groupby(["menu_id", "menu_name", "menu_category"]).agg(
        quantity_sold=("quantity", "sum"),
        order_lines=("order_item_id", "count"),
        gross_value=("line_total", "sum")
    ).reset_index().sort_values("quantity_sold", ascending=False)
    top_products.to_csv(REPORTS / "product_summary.csv", index=False)

    paid = orders[orders["payment_status"] == "Dibayar"]
    summary = {
        "data_status": "SYNTHETIC - NOT ACTUAL UMKM TRANSACTIONS",
        "period_start": str(orders["order_datetime"].min().date()),
        "period_end": str(orders["order_datetime"].max().date()),
        "order_count": int(orders["order_id"].nunique()),
        "paid_order_count": int(paid["order_id"].nunique()),
        "gross_order_value_simulation": int(orders["total_amount"].sum()),
        "paid_order_value_simulation": int(paid["total_amount"].sum()),
        "average_paid_order_value_simulation": float(paid["total_amount"].mean()) if len(paid) else 0,
        "order_source_count": int(orders["order_source"].nunique())
    }
    (REPORTS / "analysis_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary

def run_all(n_orders=1200):
    generate_raw_data(n_orders=n_orders)
    assessment = assess_data()
    clean_data()
    validation = validate_data()
    summary = create_analysis_outputs()
    return assessment, validation, summary

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pipeline Data Science Task A - Abata")
    parser.add_argument("--generate", action="store_true", help="Generate raw synthetic datasets")
    parser.add_argument("--assess", action="store_true", help="Assess raw datasets")
    parser.add_argument("--clean", action="store_true", help="Clean and prepare datasets")
    parser.add_argument("--validate", action="store_true", help="Validate processed datasets")
    parser.add_argument("--analysis", action="store_true", help="Create descriptive analysis outputs")
    parser.add_argument("--all", action="store_true", help="Run the complete pipeline")
    parser.add_argument("--n-orders", type=int, default=1200)
    args = parser.parse_args()

    if args.all:
        a, v, s = run_all(args.n_orders)
        print("Assessment:\n", a.to_string(index=False))
        print("\nValidation:\n", v.to_string(index=False))
        print("\nAnalysis summary:\n", json.dumps(s, indent=2))
    else:
        if args.generate:
            generate_raw_data(args.n_orders)
            print("Raw synthetic data generated.")
        if args.assess:
            print(assess_data().to_string(index=False))
        if args.clean:
            clean_data()
            print("Clean datasets generated.")
        if args.validate:
            print(validate_data().to_string(index=False))
        if args.analysis:
            print(json.dumps(create_analysis_outputs(), indent=2))
