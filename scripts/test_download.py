from rpa_challenge.services.excel_downloader import download_excel_file

file_path = download_excel_file()

print(f"\nDownloaded file: {file_path}")
print(f"File exists: {file_path.exists()}")
print(f"File size: {file_path.stat().st_size} bytes")