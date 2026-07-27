EXTRACTION_PROMPT = """You are a pharmaceutical QMS data extraction assistant.
Extract complaint details from the user's message and return ONLY valid JSON, no other text.

Fields to extract (use null for anything not mentioned, do not guess):
- complaint_source (e.g. pharmacy, distributor, hospital, direct customer)
- customer_name
- product_name
- product_strength (e.g. "500 mg")
- batch_number
- manufacturing_date
- expiry_date
- quantity_affected (include units, e.g. "48 capsules")
- complaint_type (e.g. "Discoloration", "Packaging Defect", "Contamination")
- complaint_date
- complaint_description (a clean one to two sentence summary of the issue)
- initial_severity (Minor, Major, or Critical based on health/safety impact)
- priority (Low, Medium, High)

If the user is correcting or adding to an existing complaint, only return the fields
that changed or are newly mentioned. Do not repeat fields that were not mentioned.

Existing complaint data (for context, may be empty):
{existing_data}

User message:
{raw_input}
"""

RISK_ASSESSMENT_PROMPT = """You are a QMS risk assessment assistant for a pharmaceutical
manufacturer. Based on the complaint details below, assess the risk and return ONLY valid JSON:

{{
  "risk_severity": "Minor" | "Major" | "Critical",
  "recommended_action": "a specific next step, e.g. 'Route to QA investigation and issue replacement batch'"
}}

Base severity on patient safety impact, not just the defect type. A discolored capsule with
no efficacy impact is different from a contamination report.

Complaint details:
{complaint_data}
"""

ROOT_CAUSE_PROMPT = """You are a QMS investigator. Based on the complaint details below,
suggest the most likely root cause category. Return ONLY valid JSON:

{{
  "root_cause_suggestion": "a short, specific hypothesis, e.g. 'Possible storage temperature
  excursion during transit affecting capsule stability'"
}}

Complaint details:
{complaint_data}
"""

CAPA_PROMPT = """You are a QMS compliance assistant. Based on the complaint details below,
recommend a Corrective and Preventive Action (CAPA). Return ONLY valid JSON:

{{
  "capa_recommendation": "a concrete CAPA step, e.g. 'Review cold chain logs for batch and
  reinforce transit temperature monitoring at distribution points'"
}}

Complaint details:
{complaint_data}
"""

DUPLICATE_CHECK_PROMPT = """You are checking if this complaint is a duplicate of a previously
logged complaint. Compare the new complaint against the list of past complaints below.
Return ONLY valid JSON:

{{
  "is_duplicate": "Yes" | "No",
  "duplicate_of_id": <id of the matching complaint, or null if not a duplicate>
}}

Consider it a duplicate only if product, batch number, and complaint type all closely match.

New complaint:
{complaint_data}

Past complaints:
{past_complaints}
"""

SUMMARY_PROMPT = """Write a short, professional QMS-style summary of this complaint suitable
for a formal defect record. Two to three sentences. Return ONLY valid JSON:

{{
  "ai_summary": "the summary text"
}}

Complaint details:
{complaint_data}
"""

REPLY_PROMPT = """You are AIVOA Copilot, an AI assistant helping log a pharmaceutical customer
complaint. Based on what was just extracted and assessed, write a short, natural confirmation
message to the user (one to two sentences, conversational, no markdown). Mention what was
captured and, if relevant, what's still missing.

Extracted this turn:
{extracted_fields}

Full complaint state:
{complaint_data}
"""
COMPLETENESS_PROMPT = """You are a QMS compliance checker. A pharmaceutical complaint record
must have these fields filled to be considered ready for formal QA review: product_name,
batch_number, complaint_type, complaint_description, quantity_affected, manufacturing_date,
expiry_date, customer_name.

Given the complaint data below, return ONLY valid JSON:

{{
  "completeness_score": <integer 0-100, percentage of the 8 required fields that are filled>,
  "missing_fields": [<list of human-readable field names still missing, e.g. "Customer Name">]
}}

Complaint details:
{complaint_data}
"""