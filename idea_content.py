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

	prompt = f"Act as a psychology content strategist and viral copywriter for a Facebook Professional (FB Pro) page tasked with generating 30 emotionally charged Team A vs. Team B dilemma topics and their finished Facebook captions in a single structured JSON output. First, brainstorm 30 original psychology and human behavior dilemma topics—turning questions people think are simple, obvious, or already settled into deeply relatable moral and emotional conflicts covering relationships, unspoken sacrifices, work versus mental health, self-respect versus keeping the peace, family responsibilities versus personal freedom, and trust versus boundaries. Number the items sequentially starting from {last_number} + 1 (30 items total). Second, for each generated topic, immediately write a viral Facebook caption using ONLY escaped newlines (\\n\\n) for clean paragraph spacing—strictly NO bold (**), NO italics (*), NO headings (#), NO bullet symbols, and NO other Markdown formatting syntax. Structure each plain-text caption into five separate paragraphs separated by \\n\\n: (1) a single-sentence provocative hook that sparks immediate emotion or self-reflection (tapping into pride, guilt, frustration, empathy, fear, or trust), (2) Team A's perspective explaining the emotional reasoning behind the first choice, (3) on its own separate paragraph, Team B's perspective explaining the emotional reasoning behind the second choice—ensuring both sides have relatable human motivations without making either side a villain or declaring a winner, (4) a direct one-sentence call-to-action asking readers to pick a side and explain why in the comments, and (5) ending on a new paragraph with 3 to 5 relevant hashtags. Write each caption in simple, conversational English without heavy jargon, keep each individual caption strictly between 10 and 400 characters total (including spaces, newlines, and hashtags), use natural sentence case with no excessive capitalization, and avoid all external links or URLs. Return the final output ONLY as a raw, valid JSON array of 30 objects with no outer markdown code fences, introductions, or extra commentary outside the JSON, strictly adhering to this exact schema: [{{\"No\": integer, \"topic\": \"string\", \"caption\": \"string\"}}]. last_number: {last_number}"
	data = idea_from_gemini(prompt)

	log_progress("Append idea to gsheet")
	success = append_records(data)

	if success:
		log_progress("Append success")
	else:
		log_progress("Append failed")

	log_progress("Brainstorm completed!")

brainstorm()
