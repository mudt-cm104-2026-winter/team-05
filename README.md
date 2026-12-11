# Calculator with history

"A calculator that keeps a history"

## What this is

This app is a calculator that helps students to calculate different assignments. This calculator can add, subtract, multiply, and divide, and it saves the history of previous calculations.

## How to run it
### With Docker Compose

    cp .env.example .env
    docker compose up -d

Then open http://localhost:8080. Put your own password into `.env` (letters, digits and `-` only).

The app image is on Docker Hub as `klentshutina15/team-05:stage-2`. To use it instead of building it yourself:

    docker compose pull app
    docker compose up -d --no-build

### Without Docker

You need Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000 in your browser. Stop it with `Ctrl+C`.

The app stores its history in Postgres, so a database must be running and `DATABASE_URL` must point to it. The Compose way above does this for you.

## Team

| GitHub | Role |
| --- | --- |
| KlentShutina15 | Seat 1 |
| Tbushi07 | Seat 2 |
| owen-debug3399 | Seat 3 |

## How we work

- Everyone clones the repository and creates their own branch with their real name.
- We write the issues we need to fix and work on as tasks.
- We separate the work equally and work on the issues together.
- After one pushes the code, the other two check it in pull requests and approve it.
- When we close an issue, we try to improve the app by adding extra features.

## Sources

2026-11-17: https://www.codechef.com/html-online-compiler -> we used it to see how the HTML and CSS code looked on a website.

## Use of AI

2026-11-16: @KlentShutina15: Gemini, we used it for commands that weren't clear to us at the beginning.
2026-11-17: @Tbushi07,@owen-debug3399: Gemini, we used it for code generation/debugging when we were stuck. After we got the code from Gemini each of us checked the app in our own branches to see the changes made.
2026-12-09: @Tbushi07, @owen-debug3399: ChatGPT, we used it for code generation/debugging when we were stuck. After we got the code from ChatGPT and each of us checked the changes in the app to confirm it.
2026-12-10: @KlentShutina15 Gemini, we sent the files with the assignment information to AI, and it explained the steps more thoroughly.
2026-12-11: @owen-debug3399: Claude, we used it for the remaining steps, and it explained the steps.
