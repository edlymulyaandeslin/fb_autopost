import gspread
import pandas as pd

from datetime import datetime
from google.oauth2.service_account import Credentials

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
client = gspread.authorize(creds)

def open_gsheet():
	sheet = client.open_by_url("https://docs.google.com/spreadsheets/d/1pvt-H43dprR4k53d2oI9kRYrqfYc9BnQSh6WEi1z0Zw/edit")
	worksheet = sheet.worksheet("Sheet1")

	return worksheet

def get_last_record():
	df_records = get_all_records()

	if not df_records.empty:
		last_record = df_records.iloc[-1].to_dict()
	else:
		last_record = None
	return last_record

def get_all_records():
	worksheet = open_gsheet()

	df_records = pd.DataFrame(worksheet.get_all_records())
	return df_records

def load_gsheet_df(worksheet):
	rows = worksheet.get_all_values()
	if len(rows) < 2:
		return pd.DataFrame()

	headers = rows[0]
	data_rows = rows[1:]
	padded_rows = [
		row + [""] * (len(headers) - len(row)) if len(row) < len(headers) else row[: len(headers)]
		for row in data_rows
	]

	df = pd.DataFrame(padded_rows, columns=headers)
	# Baris data pertama di Google Sheets selalu baris ke-2 (index 0 + 2)
	df["_row_number"] = range(2, len(df) + 2)
	return df

def find_by_id_df(df: pd.DataFrame, target_val: str | int, id_col: str = "no",) -> dict | None:
	if df.empty or id_col not in df.columns:
		return None

	target = str(target_val).strip()
	id_series = df[id_col].astype(str).str.strip()

	matched = df[id_series == target]
	if matched.empty:
		return None

	row = matched.iloc[0].to_dict()
	return row

def update_status_by_id(id):
	worksheet = open_gsheet()

	df = load_gsheet_df(worksheet)
	found = find_by_id_df(df, target_val=id, id_col="no")

	new_status = "published"
	status_col = "post_status"

	posted_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
	posted_at_col = "posted_at"

	row_num = found["_row_number"]
	headers = worksheet.row_values(1)
	if status_col not in headers:
		raise ValueError(f"Kolom '{status_col}' tidak ditemukan di header sheet.")

	if posted_at_col not in headers:
		raise ValueError(f"Kolom '{posted_at_col}' tidak ditemukan di header sheet.")

	col_num_status = headers.index(status_col) + 1
	col_num_posted_at = headers.index(posted_at_col) + 1

	worksheet.update_cell(row_num, col_num_status, new_status)
	worksheet.update_cell(row_num, col_num_posted_at, posted_at)

	return True

def append_records(items):
	worksheet = open_gsheet()

	headers = worksheet.row_values(1)
	rows_data = items_to_rows(items, headers)

	if rows_data:
		worksheet.append_rows(rows_data, value_input_option="USER_ENTERED")
		return True
	else:
		return False

def items_to_rows(items: list[dict], headers: list[str], post_status="unpublished")-> list[list]:
	if not items or not headers:
		return []

	df = pd.DataFrame(items)
	now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

	df["post_status"] = post_status
	df["posted_at"] = ""
	df["created_at"] = now_str

	return df[headers].values.tolist()

update_status_by_id(1)

