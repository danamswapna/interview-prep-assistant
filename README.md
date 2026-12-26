# AI Interview Preparation Assistant

A Streamlit app that helps freshers practise interviews using their own resume.

**Live demo:** https://swapnainterview-prep-assistant.streamlit.app/

> Please use a sample or anonymized resume. Resume text is sent to Google's Gemini API.

## Features

- Upload a PDF resume and extract its text
- Reject documents that don't look like a resume
- Identify skills, projects and experience
- Compare the resume with a job description
- Generate technical, project and HR questions by role and difficulty
- Give feedback on typed answers, with a suggested better answer
- Show a practice report with strengths, areas to improve and topics to revise
- Check answers against a small question bank (RAG) and show the source

## How it works

```text
PDF resume -> text extraction (pypdf) -> resume analysis (Gemini)
                                              |
                      job description -> skill comparison
                                              |
                                      interview questions
                                              |
                                         your answer
                                              |
question bank -> ChromaDB search -> feedback (Gemini) -> practice report
```

If no question in the bank is similar enough, feedback relies on the AI model alone, and the app says so.

## Tech stack

| Part | Tool |
|---|---|
| Interface | Streamlit |
| PDF reading | pypdf |
| Language model | Google Gemini (`gemini-3.5-flash-lite`) |
| Structured replies | Pydantic |
| Search | ChromaDB with all-MiniLM-L6-v2 embeddings |
| Tests | pytest |

## Run it on your computer

Requires Python 3.12 and a Gemini API key from Google AI Studio. Commands are for Windows PowerShell.

```powershell
git clone https://github.com/danamswapna/interview-prep-assistant.git
cd interview-prep-assistant
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a file named `.env` in the project folder:

```text
GEMINI_API_KEY=your_key_here
```

Never commit this file. It is listed in `.gitignore`.

```powershell
streamlit run app.py
```

The first reference search downloads the embedding model (about 80 MB).

## Tests

```powershell
python -m pytest -v
```

## Deployment

The app runs on Streamlit Community Cloud. Add `GEMINI_API_KEY` in the app's **Secrets** settings, not in the repository.

## Limitations

- Feedback and scores are for practice. They don't predict hiring results.
- The AI can grade wrongly, misjudge whether a file is a resume, or add details despite the prompt rules.
- In testing, the feedback included at least one factual error, so verify technical claims against official documentation.
- The app can't tell whether the claims in a resume are true.
- Contact masking covers emails, links and phone numbers, not names or other personal details.
- The question bank is small, so many questions have no matching reference.
- The search similarity threshold was chosen from only a few test queries.
- Scanned (image-only) PDFs are not supported.
- Free API tiers have usage limits, and Google may use free-tier data to improve its products.

## Planned improvements

- Evaluate question and feedback quality with a set of sample answers
- Expand the question bank