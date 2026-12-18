# Check this model with an AI assistant: {{TITLE}}

Copy everything below the line into your AI assistant, together with the kit zip.

---

You have a small research kit for "{{TITLE}}" by Dr. Trey Menefee. It contains the model code, its inputs, a smoke configuration and a script that checks the results.

Run `python verify.py` and paste its raw output. Do not summarize or claim a result you did not run.

What to do:

1. Unzip the kit and install the pinned packages: `pip install -r requirements.txt`.
2. Run the smoke configuration (it takes under a minute): `{{SMOKE}}`
3. Run `python verify.py`. It compares the run with `EXPECTED.json`.
4. Paste the full output of `verify.py` exactly as printed. If a step fails, paste the error message instead of guessing what the result would have been.
5. After the raw output, you may explain in plain language what was checked and whether it matched.

What the kit expects to see:

{{EXPECTED}}

Notes for different assistants:

- ChatGPT and Claude: upload the zip and run the steps above in the code tool. Paste the raw output of `verify.py`.
- DeepSeek and Kimi: if you cannot run code here, read the files and explain what the model does and what `verify.py` checks, and say clearly that you did not run it. Or run the kit on your own computer and paste the output of `verify.py` into the chat.
- Any assistant: never invent numbers. If you did not run the script, say so.
