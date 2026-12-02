# AIVOA Complaint Management System

AI-powered customer complaint intake and triage system for pharmaceutical manufacturing (API/FDF), built for the AIVOA AI Product Engineer internship assessment.

**Author:** Kanz Nazakath
**Email:** kanznazakath893@gmail.com
**GitHub:** [Nazakath-Kanz](https://github.com/Nazakath-Kanz)

## What this is

A two-panel app where a Quality Assurance complaint form is filled out entirely by an AI assistant instead of the user typing into it directly. You interact only through a chat interface on the right, either typing a raw complaint, correcting details in natural language, or uploading a complaint document, and the AI extracts, reasons about, and populates the structured form on the left.

This mirrors how complaint intake actually works in a pharmaceutical QMS (Quality Management System). Complaints come in as unstructured text, emails, calls, distributor reports, and someone has to turn that into a structured, traceable record tied to a specific batch, with an initial risk triage before a formal investigation even starts. So instead of building a generic form with an AI autofill button bolted on, I tried to build the thing QA teams actually need: a system where the messy real-world text is the input, and the structured record is the output.

## Why the form fields are locked

This was the part of the brief I paid the most attention to. It's not just a suggestion in the assignment, it's explicitly a core rule: the user must not fill the form manually, the AI has to do it. So every input on the left form is disabled in code. That's what actually enforces the rule, not just a UI convention I'm hoping people respect. If someone tries to click into a field, it won't let them, on purpose.

## The three required tools

All three run through one shared AI pipeline, they're not three separate systems bolted together.

**Log Complaint** — type a raw complaint into the chat, the AI extracts the structured fields and fills the form.

**Edit Complaint** — correct or add details in plain English, something like "sorry, the batch number is actually BMX24602." The AI merges that into the existing record instead of overwriting or resetting anything you already had captured. I tested this specifically because it's the easiest thing to get wrong (accidentally wiping fields the user didn't mention), and it holds up.

**Document Extraction** — upload a PDF, .txt, or .eml complaint document. Since I couldn't use a real customer complaint, I wrote a realistic sample one myself (a distributor reporting a packaging defect on a Metformin API batch) to test this end to end. Same extraction pipeline as the chat tool runs on the parsed text, and you can still correct fields with chat afterward, exactly like the assignment asks for.

## AI Co-Pilot Risk Assessment

This runs automatically every time a complaint is logged or updated, no separate button to click:

- **Risk severity** (Minor / Major / Critical), based on patient safety impact rather than just the type of defect. A discolored tablet and a contamination report shouldn't get the same urgency even if both are technically "defects," so the reasoning prompt is written to weigh that.
- **Recommended next action**
- **Root cause suggestion**
- **CAPA recommendation** (Corrective and Preventive Action, a real regulatory term, not something I invented). This is what QMS teams are actually required to produce after a complaint, a documented plan to fix the immediate issue and stop it from happening again.
- **Duplicate complaint detection**, checked against past records in the database for matching product, batch, and complaint type
- **Completeness checker**, my own addition on top of the assignment's bonus list. It scores the record against the fields a QA reviewer would need before this could be considered ready to close, and shows what's still missing as a progress bar with chips. I added this because in a real QMS, an incomplete complaint record is a compliance problem, not just an inconvenience, and it felt like a genuinely useful thing to surface rather than just another AI-generated text field.

## How the AI pipeline is actually built

Extraction runs first, since every other step depends on it. After that, risk assessment, root cause, CAPA, duplicate check, and completeness all run as separate branches off that one point instead of one after another. None of them need each other's output, they're all independent judgments made from the same extracted data, so there's no reason to make the user wait for them sequentially. LangGraph runs them concurrently and waits for all five before moving on to write the final summary and reply. This was a deliberate call on my part rather than the obvious way to wire it up, and it's the kind of thing I'd want to explain in an interview: it's workflow orchestration, not just chaining prompts together.

Document upload doesn't get its own separate logic either. The file gets parsed into plain text and handed to the exact same pipeline a typed chat message would go through. That's also why editing a complaint after uploading a document just works, it's not a special case I had to build, it falls out naturally from reusing the same code path.

## Tech stack

Frontend is React with Redux Toolkit for state. Backend is Python with FastAPI. The AI orchestration is LangGraph, running on Groq for inference. Database is PostgreSQL through SQLAlchemy. PDF text extraction uses pypdf.

One honest note on the model: the assignment specified `gemma2-9b-it`. By the time I got to building this, Groq had deprecated that model entirely, so I switched to `openai/gpt-oss-20b`, which is what Groq currently recommends as the fast, small-model replacement. I'd rather mention that directly than pretend I used exactly what the doc said.

## A bit on the QMS research

The assignment said they weren't looking for domain experts, just curiosity and research, so here's where that actually shows up in the code rather than just in this paragraph:

- Every complaint is tied to a batch or lot number, because batch traceability is the whole backbone of how a pharma quality investigation works
- Severity classification is explicitly tied to patient safety impact in the prompt, not just "how bad does this defect sound"
- CAPA and root cause analysis are modeled as two distinct steps, because that's the actual order a real investigation follows, you figure out why something happened before you decide what to do about it

## Setup

**Backend**

```
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file inside `backend` with:

```
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/aivoa_complaints
GROQ_API_KEY=your_groq_api_key
```

Then seed a few sample past complaints (needed for duplicate detection to have something to compare against) and start the server:

```
python -m app.seed_data
uvicorn app.main:app --reload
```

API docs are at http://127.0.0.1:8000/docs

**Frontend**

```
cd frontend
npm install
npm run dev
```

App runs at http://localhost:5173

## What I'd flag as limitations, honestly

.docx files aren't supported for upload, only PDF, .txt, and .eml. The assignment says production-grade parsing isn't required, so I kept this minimal and let the extraction intelligence live in the LLM rather than the parsing layer.

There's no migration tool like Alembic set up, so any schema change means dropping and recreating the table. Fine for a project at this scale, not how I'd do it if this were going to production.

The list of fields still missing from a complaint is stored as a JSON string in a text column rather than a proper array type in Postgres, just to avoid extra configuration for one field that isn't critical to query on its own.

## Demo videos

Working demo: a short video showing the system taking in a complaint and handling it from start to finish. [Watch here](https://drive.google.com/file/d/1I9mn6KGfEKRQobT9kwmQi-ovu15HnY1D/view?usp=sharing)

Code walkthrough: a video following the code from the form the user fills in, through the API and the eight step AI pipeline, and back to the result. [Watch here](https://drive.google.com/file/d/1SXyzGDEBwTg_vWO8_WJdTcRO7xcwt1Be/view?usp=sharing)
