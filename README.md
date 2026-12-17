<h1 align="center"><img src="docs/workbench.svg" width="100%" alt="Anki Workbench · Anki Desktop add-on"></h1>

<p align="center">
  <strong>0.4.1 preview</strong> &nbsp; · &nbsp; Anki Desktop (Qt6) &nbsp; · &nbsp; <a href="LICENSE">AGPL-3.0</a>
</p>
<p align="center">
  <a href="#try-a-card">Try a card</a> &nbsp; / &nbsp;
  <a href="#install">Install</a> &nbsp; / &nbsp;
  <a href="#guides">Guides</a> &nbsp; / &nbsp;
  <a href="#privacy">Privacy</a>
</p>

The first time you study a card, you might need someone to walk you through the whole answer. By the fiftieth review, **you might only need six words of it.**

Workbench helps you turn your notes into practice questions with a short answer and a worked explanation you can open whenever you need it.

## Try a card

Your notes say *“Successive percentage changes are multiplicative.”* What would that mean at the checkout?

> **A £100 item goes up by 20%, then down by 20%. Why doesn’t the price return to £100?**
>
> **£96.** The discount applies to £120.

<details>
<summary><strong>Walk me through the calculation</strong></summary>

The price went up by £20, so to get back to £100 you’d have to take £20 off. But when the shop offers 20% off, what price is on the tag? It’s £120. A fifth of that is £24. The discount wipes out the £20 increase and takes another £4 off.

</details>

<details>
<summary><strong>Try it somewhere else · Can you spot the same idea?</strong></summary>

A town’s population falls by 20%. How much does it have to grow to get back to where it started?

The useful question from the shop is **“20% of what?”** Start with 100 people. After the drop, 80 remain. Getting back to 100 takes another 20 people, a quarter of the 80 who live there now. That’s **25% growth**.

</details>


### Fix the step that trips you up

Imagine your card already gives the right answer, but you still have to look up where the 25% came from. Highlight the vague bit during review and ask Workbench to *“show me the calculation in people.”*

```diff
  25% growth
- because the base has changed.
+ because the town needs 20 people back, and 20 is a quarter of the 80 who remain.
```

Compare the suggestions and approve one. Everything outside your selection stays put.

## Install

> [!IMPORTANT]
> This preview still needs live Anki and ChatGPT Go testing. Back up your collection and try it in a disposable profile with a Basic note.

1. **Build** · From the project root, run `python build.py` with Python 3.10 or later.
2. **Install** · In Anki Desktop, open **Tools → Add-ons → Install from file**, select `Anki-Workbench-0.4.1.ankiaddon` and restart.
3. **Draft** · Open **Tools → Workbench • Manual • Draft cards**. Try *“Teach a beginner why doubling the side length of a square quadruples its area.”*
4. **Preview** · Choose **Copy prompt and paste reply**. Send the prompt in ChatGPT, paste the complete JSON reply back into Workbench and choose **Validate and preview**.

## Guides

<details>
<summary><strong>Draft cards, import them into Anki and revise a passage</strong></summary>

**Direct drafting**

In Tools → Workbench • Draft cards check that the model list appears. Choose one card. Enter “Teach a beginner why doubling both sides of a square quadruples its area.” Preview the outgoing request, then send. Expect a question, essence and walkthrough. Checks and follow-ups are optional.

**Importing drafts from either mode**

Saving exports all drafts. Import the TXT file as Basic with HTML, tab separator, Front / Back / Tags, choosing the deck and reviewing duplicate options.

**Editing a note**

During review reveal the answer. Tools → Workbench • Revise current note. Select a text block. Highlight a unique phrase within it or leave unselected for the whole displayed block. Try “Explain this phrase in simpler words without changing its meaning.” Review the outgoing content and compare the choices. Cancel to discard or confirm a replacement. Inspect the note afterwards. Only the selected range should change. A shared field affects all sibling cards.

</details>

<details>
<summary><strong>Connect ChatGPT · Manual mode, Go and direct sign-in</strong></summary>

**Using Go?** Start with **Tools → Workbench • Manual • Draft cards** for a route that works independently of third-party sign-in. Choose Economy, enter a topic, then choose **Copy prompt and paste reply**. Review the text, copy it to a ChatGPT conversation, paste the complete JSON response back and choose **Validate and preview**. Manual revision works the same way during review. You choose the model in ChatGPT. This uses your normal chat allowance. The add-on makes no network request in manual mode.

For direct access use **Tools → Workbench • ChatGPT account**. Workbench checks the granted permission and visible model catalogue. It never asks you to identify your subscription or supply an API key. OpenAI’s [help page](https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites) discusses Go and open-source tools. Its [developer quickstart](https://developers.openai.com/siwc/quickstart) lists eligible Plus and Pro users. Direct Go access is unconfirmed. If consent, models or plan usage are unavailable, use the manual actions. A profile cannot grant account access or bypass a usage limit.

Open Tools → Workbench • ChatGPT account → Continue with ChatGPT. Approve the requested plan permission in the system browser. Return to Anki within three minutes. A local callback listens on 127.0.0.1 during sign-in. Local firewall policy may block it.

Use the account menu to sign out before switching accounts. Manage usage opens ChatGPT settings. If sign-in fails check plan eligibility, permissions, network and browser. For support report the stage and error only. Never share callback URLs, tokens or sensitive notes.

</details>

<details>
<summary><strong>Choose a profile · Economy, Balanced or Maximum quality</strong></summary>

Profiles change the amount of work requested while keeping the same core teaching standard. Any account can select any profile. Manual starts on Economy and direct starts on Balanced.

| Profile | Default drafts | Maximum edit candidates | Revision context | Preferred direct model |
|---|---:|---:|---|---|
| Economy | 1 | 1 | Selected text and its block | Listed mini first, then Astra low |
| Balanced | 3 | 3 | Whole note | Astra low, then a listed mini |
| Maximum quality | 3 | 5 | Whole note and an extra self-review instruction | Astra low, then a listed mini |

Choose 1–4 drafts in any profile. Economy skips the four illustrative guides on Automatic and keeps any source or style example you provide. Select a specific goal to include its guide. Maximum quality asks for an additional check within the same response. Exact edits can return just one candidate. The profiles are preferences, with no guarantee of lower cost or better results.

All profiles cap Astra at low reasoning, including previously saved higher settings. This is the closest setting Workbench targets for Light. Exact equivalence to the ChatGPT interface is unverified. The mini fallback order is GPT-5.4 mini, GPT-5 mini, then GPT-4.1 mini, subject to account availability. These are preferences, not benchmark results.

Workbench remembers a supported choice per registration, profile and task. Other models require an explicit selection each time. If no preferred model appears, Workbench waits for your choice. Manual mode remembers its profile separately. No automatic retries or paid API fallback.

</details>

<details>
<summary><strong>Choose what to practise · Examples across four subjects</strong></summary>

Type a topic and leave the goal on Automatic, or select a practice goal. The source box holds material to learn from. The example box shows how you like cards written. Both are optional. The request preview includes everything sent to the model.

| Goal | Example request |
|---|---|
| Recall or produce | Practise ordering a coffee in Spanish. Give me the situation in English. |
| Explain or distinguish | Why does a 20% decrease fail to undo a 20% increase? |
| Solve, build or perform | Scale a recipe from four to six portions. Show the units. |
| Interpret or evaluate | Which details in my supplied poem suggest a change of mood? Allow alternative readings. |

The add-on loads its own Markdown skills. In Balanced and Maximum quality, Automatic includes the four short guides so the model can select an approach. A selected goal loads just its own guide alongside the authoring workflow. Revising a passage loads only the revision skill. Each direct action uses a single inference request. There is no additional planning or grading call. The model can flag missing source material. A local check rejects an exact repeat of the essence as a walkthrough. Neither mechanism guarantees accuracy.

The internal package ID is retained so earlier installations update in place. Personal preferences in other chats are never assumed.

</details>

## Privacy

**Check the request preview before sending.** Economy revisions include the selected passage and its surrounding text block. Balanced and Maximum quality include text from **every field** of the note. Manual transfer uses your system clipboard.

<details>
<summary><strong>Data, account permissions and usage limits</strong></summary>

Eligible requests consume ChatGPT plan allowance or credits. There is no separate paid API fallback. Sign-in and model lookup do not send notes. Generation includes instructions, your brief and any supplied source and style example. Economy revisions include the field name, selected passage, containing text block and instructions. Other profiles also include text from ALL fields of the note. Manual mode copies the same material to your system clipboard on request. Clipboard history may retain it. Inspect the preview before sending. Never send secrets. Direct requests use store=false, which does not guarantee zero provider retention. Closing a dialog does not cancel an already submitted request.

The add-on keeps profile and model choices, a host ID, account labels, subject and issued client IDs in local add-on configuration shared across profiles. Access and refresh tokens are in process memory only. Sign in again after restarting or closing a profile. Explicit sign-out attempts remote revocation. Closing Anki only drops local session access. Manage or disconnect the integration in ChatGPT settings. Other installed add-ons share Anki's process, so use trusted add-ons only.

</details>

<details>
<summary><strong>Supported notes, editing limits and security caveats</strong></summary>

Supports ordinary Basic text notes. Avoid cloze, media directives, MathJax and custom note types. One HTML text run per edit. Newline replacement uses line breaks. Anki may normalise HTML. No custom revision history. Back up the collection first. Local checks validate format and edit scope, not accuracy. The bundled generation and revision instructions do not read ChatGPT history, saved memories or external skills.

This preview implements the public local app flow described at https://developers.openai.com/siwc/token-sharing-open-source. Availability and protocol may change. Before public distribution review the latest provider terms and branding, validate platform compatibility and obtain security review, especially of the standalone RS256 verifier. It accepts only the documented issuer, RS256 and exponent 65537. No live eligibility, commercial approval or security audit is implied.

</details>

## Development

<details>
<summary><strong>Run the tests and contribute</strong></summary>

Run the standalone smoke tests in a virtual environment with the test-only dependency installed.

```sh
python -m pip install cryptography
python test_workbench.py
```

These checks use synthetic notes, temporary signing keys, a loopback callback and simulated OpenAI responses. They require no real account or deck. Run with assertions enabled.

Include OS, Anki version, reproduction steps and expected behaviour. Use synthetic notes. Keep sign-in URLs, personal decks, account settings and credentials out of issues and pull requests. Run the smoke tests before submitting changes.

</details>

[Evaluation guide](EVALUATION.md) · [AGPL-3.0-only](LICENSE) · Independent project unaffiliated with Anki and OpenAI.
