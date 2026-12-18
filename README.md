<h1 align="center"><img src="docs/workbench.svg" width="100%" alt="Anki Workbench · Anki Desktop add-on"></h1>

<p align="center">
  <strong>0.4.1 preview</strong> &nbsp; · &nbsp; Anki Desktop (Qt6) &nbsp; · &nbsp; <a href="LICENSE">AGPL-3.0</a>
</p>
<p align="center">
  <a href="#edit-a-passage">Edit a passage</a> &nbsp; / &nbsp;
  <a href="#try-a-card">Try a card</a> &nbsp; / &nbsp;
  <a href="#install">Install</a> &nbsp; / &nbsp;
  <a href="#guides">Guides</a> &nbsp; / &nbsp;
  <a href="#privacy">Privacy</a>
</p>

Sometimes you know exactly where a card loses you. The answer makes sense until you reach one sentence, and every time the card comes up you have to work out what the author meant.

With Anki Workbench, you can **highlight that sentence, explain what’s missing and compare rewrites** while you review. You can also draft new cards with a short answer and a worked explanation that folds away.

## Edit a passage

Suppose you’re studying the line *“The clock on the wall swallowed another minute of his life.”* Your card explains *swallowed* beautifully, then ends with *“The word ‘another’ adds emphasis.”* Emphasis on what?

1. Reveal the answer and open **Tools → Workbench • Revise current note**.
2. Choose the text block containing the sentence. Highlight the final sentence.
3. In **What should change?**, write *“Explain what ‘another’ tells us about how often this happens.”*
4. Preview the request, send it and compare the suggestions. Here’s one possible edit.

```diff
- The word ‘another’ adds emphasis.
+ ‘Another’ suggests the clock has swallowed minutes before and will keep doing so.
```

**Only the selected words can change.** Approve the replacement you like or cancel. The explanation of *swallowed* stays exactly as you wrote it.

<details>
<summary><strong>What can I annotate? What stays locked?</strong></summary>

You can target a question, a short answer or part of a walkthrough. Select a unique phrase within one text block, or leave the selection empty to revise that whole block. Your annotation guides this edit. It isn’t stored as a permanent comment.

The lock limits what Workbench can **change**. Balanced and Maximum quality can still send other fields as context. See [Privacy](#privacy). Changes to a shared note field appear on every card that uses it.

</details>

## Try a card

The first time you study a card, you might need someone to walk you through the whole answer. By the fourth review, **you might only need six words of it.**

Your notes say *“Successive percentage changes are multiplicative.”* What would that mean at the checkout?

> **A £100 item goes up by 20%, then down by 20%. Why doesn’t the price return to £100?**
>
> **£96.** The discount applies to £120.

<details>
<summary><strong>Walk me through the calculation</strong></summary>

Suppose an item costs £100. A 20% increase takes it to £120.

A subsequent 20% decrease removes £24, leaving £96.

The percentage is identical, but the amount to which it applies has changed.

</details>

<details>
<summary><strong>Try it somewhere else · Can you spot the same idea?</strong></summary>

A town’s population falls by 20%. How much does it have to grow to get back to where it started?

Suppose the town has 100 residents. A 20% decrease brings the population down to 80.

To return to 100, the town needs 20 more residents. We measure that increase against the current population of 80, so the required growth is **20 ÷ 80 = 25%**.

The same 20 people represent 20% of the original population and 25% of the smaller one.

</details>

## Install

> [!IMPORTANT]
> This preview still needs live Anki and ChatGPT Go testing. Back up your collection and try it in a disposable profile with a Basic note.

1. **Build** · From the project root, run `python build.py` with Python 3.10 or later.
2. **Install** · In Anki Desktop, open **Tools → Add-ons → Install from file**, select `Anki-Workbench-0.4.1.ankiaddon` and restart.
3. **Connect ChatGPT** · Open **Tools → Workbench • ChatGPT account → Continue with ChatGPT**. Approve plan access in your browser and return to Anki within three minutes.
4. **Draft your first card** · Open **Tools → Workbench • Draft cards**. Enter a topic, choose **Preview exact request**, then **Send once using ChatGPT plan**. Review the draft right in Anki.

## Guides

<details>
<summary><strong>Draft cards, import them into Anki and revise a passage</strong></summary>

**Direct drafting**

In Tools → Workbench • Draft cards check that the model list appears. Choose one card. Enter “Teach a beginner why doubling the side length of a square quadruples its area.” Preview the outgoing request, then send. Expect a question, essence and walkthrough. Checks and follow-ups are optional.

**Importing drafts**

Saving exports all drafts. Import the TXT file as Basic with HTML, tab separator, Front / Back / Tags, choosing the deck and reviewing duplicate options.

**Editing a note**

During review reveal the answer. Tools → Workbench • Revise current note. Select a text block. Highlight a unique phrase within it or leave unselected for the whole displayed block. Try “Explain this phrase in simpler words without changing its meaning.” Review the outgoing content and compare the choices. Cancel to discard or confirm a replacement. Inspect the note afterwards. Only the selected range should change. A shared field affects all sibling cards.

</details>

<details>
<summary><strong>Troubleshoot your ChatGPT connection</strong></summary>

Start with **Continue with ChatGPT** on every plan, including Go. Workbench checks which permissions and models your account has. You don’t need an API key. Direct access on Go is still unverified.

| Where you get stuck | What to check |
|---|---|
| The browser opens the wrong account | Sign out in **Workbench • ChatGPT account**, then reconnect with the intended account or workspace. |
| Anki is still waiting after sign-in | Check your connection and default browser. Anki listens on `127.0.0.1` for three minutes. If the request timed out, restart sign-in. A local firewall may block the callback. |
| You signed in but can’t see any models | Check that you approved plan access and that your account is [eligible for app usage](https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites). Reconnect after correcting permissions. |
| You can see models but a request fails | Check **Manage usage** for account limits. If you’ve reached a limit, wait for it to reset before retrying. |

If you need support, share the step that failed and the error message. Keep callback URLs, tokens and private notes out of reports.

**Last resort · Manual transfer**

Use this only if you’ve tried the relevant fixes and still can’t connect Workbench to ChatGPT, or if your account doesn’t support direct access.

1. Open **Tools → Workbench • Manual • Draft cards** or **Manual • Revise current note**.
2. Enter your instructions and choose **Copy prompt and paste reply**. Review the prompt, then select **Copy prompt to clipboard**.
3. Send it in ChatGPT. Paste the complete JSON reply back into Workbench and choose **Validate and preview**.

You can still compare edits and preview cards in Anki. ChatGPT’s normal usage limits apply. Workbench makes no network request in this mode.

</details>

<details>
<summary><strong>Choose a profile · Economy, Balanced or Maximum quality</strong></summary>

Profiles change the amount of work requested while keeping the same core teaching standard. Any account can select any profile. Direct mode starts on Balanced. Manual mode defaults to Economy.

| Profile | Default drafts | Maximum edit candidates | Revision context | Preferred direct model |
|---|---:|---:|---|---|
| Economy | 1 | 1 | Selected text and its block | Listed mini first, then GPT-6.3 Astra Light |
| Balanced | 3 | 3 | Whole note | GPT-6.3 Astra Light, then a listed mini |
| Maximum quality | 3 | 5 | Whole note and an extra self-review instruction | GPT-6.3 Astra Light, then a listed mini |

Choose 1–4 drafts in any profile. Economy skips the four illustrative guides on Automatic and keeps any source or style example you provide. Select a specific goal to include its guide. Maximum quality asks for an additional check within the same response. Exact edits can return just one candidate. The profiles are preferences, with no guarantee of lower cost or better results.

**Balanced and Maximum quality prefer GPT-6.3 Astra Light.** If your account doesn’t list it, Workbench selects the first available model from **GPT-5.4 mini → GPT-5 mini → GPT-4.1 mini**. Economy tries those mini models first.

The version is specific. Workbench requests `gpt-6.3-astra` with `reasoning.effort` set to `low` ([Light in the picker](https://developers.openai.com/api/docs/guides/model-selection)). It never automatically substitutes a different Astra version or increases reasoning effort.

Workbench remembers choices from this list per account registration, profile and task. You can also explicitly choose another model offered by your account for the current request. If none of the preferred models appear, Workbench waits for your choice. There are no automatic retries or paid API fallback.

</details>

<details>
<summary><strong>Choose what to practise · One topic, four practice goals</strong></summary>

Type a topic and leave the goal on Automatic, or select a practice goal. The source box holds material to learn from. The example box shows how you like cards written. Both are optional. The request preview includes everything sent to the model.

Suppose you’re studying **averages**. Which goal you choose depends on what you want to be able to do when the card comes up.

| Goal | What you want to practise | Example request |
|---|---|---|
| Recall or produce | Remember a definition | “What does *median* mean?” |
| Explain or distinguish | Explain why two measures behave differently | “If the most expensive house on a street doubles in price, why does the mean rise while the median stays the same?” |
| Solve, build or perform | Work through a calculation | “Five homes sold for £180k, £210k, £200k, £190k and £720k. Show me how to calculate the mean and median.” |
| Interpret or evaluate | Judge whether a claim is fair | “An estate agent says a typical home here costs £300k. The mean is £300k, but four of the five homes sold for £210k or less. Is that a fair description? Why?” |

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
