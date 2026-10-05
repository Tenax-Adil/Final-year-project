import os
import urllib.request
import zipfile
import json

base_dir = "/home/adil/final year project/downloaded_datasets"
os.makedirs(base_dir, exist_ok=True)

# 1. UCI SMS Spam Collection
uci_url = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"
uci_zip = os.path.join(base_dir, "sms_spam_collection.zip")
uci_out = os.path.join(base_dir, "uci_sms_spam_collection")

print("--> Downloading UCI SMS Spam Collection...")
try:
    urllib.request.urlretrieve(uci_url, uci_zip)
    with zipfile.ZipFile(uci_zip, 'r') as zip_ref:
        zip_ref.extractall(uci_out)
    if os.path.exists(uci_zip):
        os.remove(uci_zip)
    print("✓ UCI SMS Spam Collection extracted successfully!")
except Exception as e:
    print(f"Error downloading UCI: {e}")

# 2. Hugging Face datasets direct download
# Hugging Face provides direct raw file endpoints
hf_datasets = [
    {
        "name": "CloveAI_india_spam_sms",
        "url": "https://huggingface.co/datasets/CloveAI/india-spam-sms/resolve/main/train.csv",
        "filename": "CloveAI_india_spam_sms.csv"
    },
    {
        "name": "sidzzz07_scamshield",
        "url": "https://huggingface.co/datasets/sidzzz07/scamshield-dataset/resolve/main/dataset.csv",
        "filename": "scamshield_dataset.csv"
    },
    {
        "name": "mitulshah_transaction_categorization",
        "url": "https://huggingface.co/datasets/mitulshah/transaction-categorization/resolve/main/data/train-00000-of-00001.parquet",
        "filename": "transaction_categorization.parquet"
    }
]

for ds in hf_datasets:
    print(f"--> Checking / Downloading HuggingFace dataset: {ds['name']}...")
    target_path = os.path.join(base_dir, ds["filename"])
    try:
        req = urllib.request.Request(ds["url"], headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp, open(target_path, 'wb') as f:
            f.write(resp.read())
        print(f"✓ {ds['name']} downloaded: {os.path.getsize(target_path):,} bytes")
    except Exception as e:
        print(f"Direct download attempt failed for {ds['name']}: {e}")

