#!/usr/bin/env python3

import requests, os
import argparse

from dotenv import load_dotenv
from utils import log_progress
from gsheet import get_all_records, update_status_by_id

load_dotenv()

parser = argparse.ArgumentParser(
	description="Facebook post automation\nMade by Lin.",
	formatter_class=argparse.RawTextHelpFormatter
)

parser.add_argument("-t", "--type",  help="Type post formatter: (text/image)", default="text")

args = parser.parse_args()

PAGE_ID = os.getenv("PAGE_ID")
PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")

def post_to_group(group_id: str, access_token: str, message: str) -> dict | None:
	try:
		url = f"https://graph.facebook.com/v27.0/{group_id}/feed"
		payload = {
			"message": message,
			"access_token": access_token,
		}

		response = requests.post(url, data=payload, timeout=15)
		result = response.json()

		if not response.ok or "error" in result:
			err_msg = result.get("error", {}).get("message", response.text)
			log_progress(f"Posting to group failed. ERROR: {err_msg}")
			return None

		log_progress(f"Posting to group successfully! Post ID: {result.get('id')}")
		return result

	except Exception as e:
		log_progress(f"Posting to group failed. ERROR: {e}")
		return None

def post_text(PAGE_ID, PAGE_ACCESS_TOKEN, message):
	try:
		url = f"https://graph.facebook.com/v27.0/{PAGE_ID}/feed"

		data = {
			"message": message,
			"access_token": PAGE_ACCESS_TOKEN
		}

		response = requests.post(url, data=data)

	except Exception as e:
		log_progress(f"Posting failed. ERROR: {e}")

def post_image(PAGE_ID, PAGE_ACCESS_TOKEN, message):
	try:
		url = f"https://graph.facebook.com/v27.0/{PAGE_ID}/photos"

		FILE_ID = "171w-W7VJ3eQ16wwWvYe15OnHNOzA8yPr"  # Ambil ID dari URL Google Drive[span_4](start_span)[span_4](end_span)
		direct_url = f"https://drive.google.com/uc?export=download&id={FILE_ID}"

		data = {
        		"url": direct_url,
		        "message": message,
        		"access_token": PAGE_ACCESS_TOKEN
		}

		response = requests.post(url, data=data)

		log_progress("Posting image successfully!")
	except Exception as e:
        	log_progress(f"Posting failed. ERROR: {e}")

def format_fb_message(raw_caption: str) -> str:
	# Ubah literal "\\n" dari gsheet menjadi newline asli jika ada
	text = raw_caption.replace("\\n", "\n").strip()

 	# Rapikan spasi berlebih per baris tanpa merusak newline
	lines = [line.strip() for line in text.splitlines()]
	cleaned = "\n".join(lines)

	# Batasi maksimal 2 newline berturut-turut agar paragraf rapi
	while "\n\n\n" in cleaned:
		cleaned = cleaned.replace("\n\n\n", "\n\n")

	return cleaned


type = args.type.lower()

if type == "text":
	log_progress("Get content from gsheet...")
	records = get_all_records()
	unpublished = records.query("post_status == 'unpublished'")

	data_post = unpublished.iloc[0]

	topic = str(data_post["topic"]).strip()
	data_id = str(data_post["no"]).strip()
	caption = format_fb_message(str(data_post["caption"]).strip())

	log_progress("Post text starting...")
	log_progress(f"Topic - '{topic}'")
	post_text(PAGE_ID, PAGE_ACCESS_TOKEN, caption)
	log_progress("Posting successfully!")

	log_progress("Updating status in gsheet...")
	success = update_status_by_id(data_post["no"])
	if success:
		log_progress("Update status in gsheet completed!")

#elif type == "image":
#	log_progress("Post image starting...")
#else:
#	log_progress("Invalid type formatter (text/image)")
