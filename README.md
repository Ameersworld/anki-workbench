# Anki Workbench

An experimental Anki Desktop add-on for drafting worked flashcards and revising a selected passage using an eligible ChatGPT plan.

**0.3 preview** · Designed for Qt6 Anki Desktop. The live interface and real sign-in flow still need testing. Start in a disposable profile with ordinary Basic notes.

## Two ways to use it

* **Draft cards** generates one to four cards from a learning objective. Each card has a short answer, a folded explanation, and optional exercises or follow-ups. Preview the batch and save an Anki-compatible text file.
* **Revise current note** lets you select a passage in the add-on editor and compare up to three rewrites. The add-on inserts the chosen plain text into the selected range after checking the original note for intervening edits.

## Model choices

Drafting preselects GPT-6.3 Astra with low reasoning when its exact model ID is listed. Low is an API setting. Equivalence to the ChatGPT Light preset has not been verified. Otherwise the first visible model is selected with its default reasoning. Revision starts with the first visible model too. Choose a different available model before sending. Workbench remembers successful choices separately for drafts and edits per account registration. Fixed reasoning levels are offered only for Astra. If a request fails, try the model default. No automatic retries or paid API fallback.

## How the teaching skills work

Type a topic and leave the goal on Automatic, or select a practice goal. The source box holds material to learn from. The example box shows how you like cards written. Both are optional. The request preview includes everything sent to the model.

| Goal | Example request |
|---|---|
| Recall or produce | Practise ordering a coffee in Spanish. Give me the situation in English. |
| Explain or distinguish | Why does a 20% decrease fail to undo a 20% increase? |
| Solve, build or perform | Scale a recipe from four to six portions. Show the units. |
| Interpret or evaluate | Which details in my supplied poem suggest a change of mood? Allow alternative readings. |

The add-on loads its own Markdown skills. Automatic includes the four short guides so the model can select an approach. A selected goal loads just its own guide alongside the authoring workflow. Revising a passage loads only the revision skill. Each action uses a single inference request. There is no additional planning or grading call. The model can flag missing source material. A local check rejects an exact repeat of the essence as a walkthrough. Neither mechanism guarantees accuracy.

The internal package ID is retained so earlier installations update in place. Personal preferences in other chats are never assumed.

## Build and test

From the project root, use Python 3.10 or later. The build needs only the standard library.

```sh
python build.py
```

Run the standalone smoke tests in a virtual environment with the test-only dependency installed.

```sh
python -m pip install cryptography
python test_workbench.py
```

These checks use synthetic notes, temporary signing keys, a loopback callback and simulated OpenAI responses. They require no real account or deck. Run with assertions enabled.

## Install and try it
1. In Anki Desktop open Tools → Add-ons → Install from file, choose the .ankiaddon and restart. Use a disposable profile with a copy of an ordinary Basic note for testing.
2. Open Tools → Workbench • ChatGPT account → Continue with ChatGPT. Approve the requested plan permission in the system browser. Return to Anki within three minutes. A local callback listens on 127.0.0.1 during sign-in. Local firewall policy may block it.
3. In Tools → Workbench • Draft cards check that the model list appears. Choose one card. Enter “Teach a beginner why doubling both sides of a square quadruples its area.” Preview the outgoing request, then send. Expect a question, essence and walkthrough. Checks and follow-ups are optional. Saving exports all drafts. Import the TXT file as Basic with HTML, tab separator, Front / Back / Tags, choosing the deck and reviewing duplicate options.
4. During review reveal the answer. Tools → Workbench • Revise current note. Select a text block. Highlight a unique phrase within it or leave unselected for the whole displayed block. Try “Explain this phrase in simpler words without changing its meaning.” Review the outgoing content and compare the choices. Cancel to discard or confirm a replacement. Inspect the note afterwards. Only the selected range should change. A shared field affects all sibling cards.
5. Use the account menu to sign out before switching accounts. Manage usage opens ChatGPT settings. If sign-in fails check plan eligibility, permissions, network and browser. For support report the stage and error only. Never share callback URLs, tokens or sensitive notes.

## Limits and privacy
Eligible requests consume ChatGPT plan allowance or credits. There is no separate paid API fallback. Sign-in and model lookup do not send notes. Generation sends instructions and your supplied brief. Revision sends the selection, instructions and plain text from ALL fields on that note. Inspect the preview before sending. Never send secrets. Requests use store=false, which does not guarantee zero provider retention. Closing a dialog does not cancel an already submitted request.

The add-on keeps a host ID, account labels, subject and issued client IDs in local add-on configuration shared across profiles. Access and refresh tokens are in process memory only. Sign in again after restarting or closing a profile. Explicit sign-out attempts remote revocation. Closing Anki only drops local session access. Manage or disconnect the integration in ChatGPT settings. Other installed add-ons share Anki's process, so use trusted add-ons only.

Supports ordinary Basic text notes. Avoid cloze, media directives, MathJax and custom note types. One HTML text run per edit. Newline replacement uses line breaks. Anki may normalise HTML. No custom revision history. Back up the collection first. Local checks validate format and edit scope, not accuracy. The bundled generation and revision instructions do not read ChatGPT history, saved memories or external skills.

This preview implements the public local app flow described at https://developers.openai.com/siwc/token-sharing-open-source. Availability and protocol may change. Before public distribution review the latest provider terms and branding, validate platform compatibility and obtain security review, especially of the standalone RS256 verifier. It accepts only the documented issuer, RS256 and exponent 65537. No live eligibility, commercial approval or security audit is implied.

## Contributing

Include OS, Anki version, reproduction steps and expected behaviour. Use synthetic notes. Keep sign-in URLs, personal decks, account settings and credentials out of issues and pull requests. Run the smoke tests before submitting changes.

## Licence

GNU Affero General Public License version 3 only. See [LICENSE](LICENSE). This independent project is unaffiliated with Anki and OpenAI.
