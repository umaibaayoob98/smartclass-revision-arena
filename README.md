# SmartClass Revision Arena

A teacher-controlled classroom quiz app built with Streamlit.

## What it does
- Displays multiple-choice questions on a classroom screen or smartboard.
- Lets the teacher filter by class and topic.
- Reveals the correct answer only when the teacher clicks.
- Keeps a four-team scoreboard.
- Allows the teacher to import and export question banks in JSON format.
- Students do not need phones, accounts, or internet access on their own devices. Only the teacher's computer needs to run the app.

## Files
- `streamlit_app.py` — the app
- `questions.json` — starter Grade 7 English question bank
- `requirements.txt` — Python dependency list

## Deploy on Streamlit Community Cloud
1. Sign in to GitHub and create a **new public repository** (for example, `smartclass-revision-arena`).
2. Upload all three files from this folder to the repository's top level.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Choose **Create app** / **Deploy an app**.
5. Select your repository, branch (`main`), and main file path (`streamlit_app.py`).
6. Click **Deploy**. Streamlit will provide a public `*.streamlit.app` link.
7. In the app's sharing/settings controls, make sure it is public if you want students or colleagues to open the link without signing in. Students do not need to open the link if you are displaying it on the smartboard.

## Add more questions
Use the app's sidebar to import a JSON question bank. Each question should follow this structure:

```json
{
  "cls": "Grade 6 English",
  "cat": "grammar",
  "q": "Which word is an adverb?",
  "a": ["quick", "quickly", "quickness", "quicker"],
  "c": 1,
  "e": "Quickly describes how an action is done."
}
```

`c` is the zero-based index of the correct option: 0 for A, 1 for B, 2 for C, and 3 for D.

## Important
The included starter bank contains Grade 7 English revision questions. Please review the answer key before using it in a formal assessment. You can import separate question banks for other classes and topics from the sidebar.
