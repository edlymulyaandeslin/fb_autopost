#!/usr/bin/env python3

from gemini import idea_from_gemini
from gsheet import get_all_records, get_last_record, append_records
from utils import log_progress

def brainstorm():
	log_progress("Brainstorm started!")
	last_record = get_last_record()
	if last_record is None:
		last_number = 0
	else:
		last_number = last_record["no"]

	log_progress("Request idea to gemini")
	prompt = f"Act as a psychology content strategist and viral copywriter for a Facebook Professional (FB Pro) page tasked with generating 30 emotionally charged Team A vs. Team B dilemma topics and their finished Facebook captions in a single structured JSON output. First, brainstorm 30 original psychology and human behavior dilemma topics—turning questions people think are simple, obvious, or already settled into deeply relatable moral and emotional conflicts covering relationships, unspoken sacrifices, work versus mental health, self-respect versus keeping the peace, family responsibilities versus personal freedom, and trust versus boundaries. Number the items sequentially starting from {last_number} + 1 (30 items total). Second, for each generated topic, immediately write a viral Facebook caption structured with a single-sentence provocative hook that sparks immediate emotion or self-reflection (tapping into pride, guilt, frustration, empathy, fear, or trust), followed by a two-to-three-sentence dilemma that fairly contrasts Team A and Team B using relatable human motivations without making either side a villain or declaring a winner, and close with a direct one-sentence call-to-action asking readers to pick a side and explain why in the comments. Write each caption in simple, conversational English without heavy jargon, keep each individual caption strictly between 10 and 400 characters total (including spaces, line breaks, and hashtags), use natural sentence case with no excessive capitalization, avoid all external links or URLs, and end each caption with 3 to 5 relevant hashtags. Return the final output ONLY as a raw, valid JSON array of 30 objects with no markdown code fences, introductions, or extra commentary outside the JSON, strictly adhering to this exact schema: [{{'No': integer, 'topic': 'string', 'caption': 'string'}}]. last_number: {last_number}"

	data = idea_from_gemini(prompt)

	log_progress("Append idea to gsheet")
	success = append_records(data)

	if success:
		log_progress("Append success")
	else:
		log_progress("Append failed")

	log_progress("Brainstorm completed!")

brainstorm()
