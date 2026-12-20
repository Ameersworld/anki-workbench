<h1 align="center"><img src="docs/workbench.svg" width="100%" alt="Anki Workbench · Anki Desktop add-on"></h1>

<p align="center">
  <strong>v0.6.0 preview</strong> &nbsp; · &nbsp;
  <a href="#install">Install</a> &nbsp; · &nbsp;
  <a href="#guides">Guides</a> &nbsp; · &nbsp;
  <a href="#privacy">Privacy</a>
</p>

## Try a card

The first time you study a card, you might need someone to walk you through the whole answer. By the fourth review, **you might only need six words of it.**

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

## Edit a passage

Highlight the part of a card that keeps tripping you up. Tell Workbench what’s missing.

| Editing a walkthrough | Why does a £100 item end up £4 cheaper? |
|:--|:--|
| **Selected text** | “The base changed.” |
| **Your annotation** | “Show me where the extra £4 came from.” |
| **Suggested edit** | “A 20% rise adds £20. Taking 20% off £120 removes £24, leaving the price £4 lower.” |

**You choose the replacement.** Everything outside your selection stays locked.

<details>
<summary>How to annotate a passage during review</summary>

1. Reveal the answer and open **Tools → Workbench • Revise current note**.
2. Highlight words directly in the scrolling note. Stay within a single text block. Repeated phrases are supported.
3. Describe the change, preview the request and compare the suggestions. Approve one or cancel.

Your instruction applies to this edit only. A shared field changes on every card that uses it. Locked text can still be sent as context. See [Privacy](#privacy).

</details>

## Install

<details>
<summary><strong>Set up Anki Desktop and connect ChatGPT</strong></summary>

> [!IMPORTANT]
> The previous build passed a user test on Anki Desktop 26.11 for macOS. The new features and direct Go access still need live verification. Back up your collection and try it in a disposable profile with a Basic note.

1. **Build** · From the project root, run `python build.py` with Python 3.10 or later.
2. **Install** · In Anki Desktop, open **Tools → Add-ons → Install from file**, select `Anki-Workbench-0.6.0.ankiaddon` and restart.
3. **Connect ChatGPT** · Open **Tools → Workbench • ChatGPT account → Continue with ChatGPT**. On macOS, tick **Stay signed in** to use Keychain. Approve access in the browser and return within three minutes.
4. **Draft your first card** · Open **Tools → Workbench • Draft cards**. Enter a topic, choose **Preview exact request**, then **Send once using ChatGPT plan**. Watch the progress indicator while waiting. Preview your cards, choose a destination and click **Add previewed cards to deck**.

</details>

## Guides

<details>
<summary><strong>Reuse your starting point and learning objective</strong></summary>

In **Draft cards**, open **Learning profile**. Choose a subject, describe what you already know and pick or type an objective. For example, you might be comfortable with Linux but new to DNS and want to troubleshoot outages.

- **Save and use** stores a preset under the subject name. Select it again in later sessions.
- **Use for this draft** applies changes without updating the preset.
- **Clear profile** removes learner details from this form. **Delete saved** removes the selected preset.

Drafts start without a preset. The selected details appear in the request preview, including in manual mode. They stay separate from revisions. Presets are stored as plain text in local add-on settings, grouped by Anki profile folder. Avoid sensitive information. The usage profile controls how much work to request, independently of your learning profile.

</details>

<details>
<summary><strong>Draft, import and revise cards</strong></summary>

**Direct drafting**

In Tools → Workbench • Draft cards check that the model list appears. Choose one card. Enter “Teach a beginner why doubling the side length of a square quadruples its area.” Preview the outgoing request, then send. Expect a question, essence and walkthrough. Checks and follow-ups are optional.

**Importing drafts**

Choose an existing regular deck and click **Add previewed cards to deck**. All drafts are added together as standard Basic notes. An invalid or duplicate front stops the batch before insertion. If your note type is renamed or customised, use **Export TXT instead** and import with HTML enabled, tab separator and Front / Back / Tags.

**Editing a note**

During review reveal the answer. Tools → Workbench • Revise current note. Highlight the exact phrase in the note. Select one paragraph or code line at a time. Try “Explain this phrase in simpler words without changing its meaning.” Review the outgoing content and compare the choices. Cancel to discard or confirm a replacement. Inspect the note afterwards. Only the selected range should change. A shared field affects all sibling cards.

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
<summary><strong>Compare usage profiles</strong></summary>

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
<summary><strong>Choose a learning goal</strong></summary>

Type a topic and leave the goal on Automatic, or select a practice goal. The source box holds material to learn from. The example box shows how you like cards written. Both are optional. The request preview includes everything sent to the model.

Suppose you’re studying **averages**. Which goal you choose depends on what you want to be able to do when the card comes up.

| Goal | What you want to practise | Example request |
|---|---|---|
| Recall or produce | Remember a definition | “What does *median* mean?” |
| Explain or distinguish | Explain why two measures behave differently | “If the most expensive house on a street doubles in price, why does the mean rise while the median stays the same?” |
| Solve, build or perform | Work through a calculation | “Five homes sold for £180k, £210k, £200k, £190k and £720k. Show me how to calculate the mean and median.” |
| Interpret or evaluate | Judge whether a claim is fair | “An estate agent says a typical home here costs £300k. The mean is £300k, but four of the five homes sold for £210k or less. Is that a fair description? Why?” |

Every drafting profile includes a short example of when to ask directly and when to give a case. See the [question design comparisons](EVALUATION.md#question-design). In Balanced and Maximum quality, Automatic includes the four short guides so the model can select an approach. A selected goal loads just its own guide alongside the authoring workflow. Revising a passage loads only the revision skill. Each direct action uses a single inference request. There is no additional planning or grading call. The model can flag missing source material. A local check rejects an exact repeat of the essence as a walkthrough. Neither mechanism guarantees accuracy.

The internal package ID is retained so earlier installations update in place. Personal preferences in other chats are never assumed.

</details>

## Privacy

**Preview before sending.** Economy shares the selected block. Balanced and Maximum quality share text from **all note fields**. Manual transfer uses your clipboard.

<details>
<summary><strong>Data, account permissions and usage limits</strong></summary>

Eligible requests consume ChatGPT plan allowance or credits. There is no separate paid API fallback. Sign-in and model lookup do not send notes. Generation includes instructions, your brief and any supplied source and style example. Economy revisions include the field name, selected passage, containing text block and instructions. Other profiles also include text from ALL fields of the note. Manual mode copies the same material to your system clipboard on request. Clipboard history may retain it. Inspect the preview before sending. Never send secrets. Direct requests use store=false, which does not guarantee zero provider retention. Closing a dialog does not cancel an already submitted request.

The add-on keeps profile and model choices, a host ID, account labels, subject and issued client IDs in local add-on configuration shared across profiles. Access tokens stay in memory.

On macOS, enable **Stay signed in** at login to store the renewable credential in Keychain for this Anki profile and account. Workbench attempts renewal on first use after a restart. macOS may ask for Keychain access. If the network is unavailable, close and retry later. Expired or revoked sessions require sign-in. Other platforms and unchecked sessions use memory only.

Sign out via **Workbench • ChatGPT account** to clear the saved credential and attempt remote revocation. Closing Anki alone leaves an opted-in Keychain entry intact. Manage or disconnect the integration in ChatGPT settings. Other installed add-ons share Anki's process, so use trusted add-ons only.

</details>

<details>
<summary><strong>Supported notes, editing limits and security caveats</strong></summary>

Supports ordinary Basic text notes. Avoid cloze, media directives, MathJax and custom note types. One HTML text run per edit. Newline replacement uses line breaks. Anki may normalise HTML. No custom revision history. Back up the collection first. Local checks validate format and edit scope, not accuracy. The bundled generation and revision instructions do not read ChatGPT history, saved memories or external skills.

This preview implements the public local app flow described at https://developers.openai.com/siwc/token-sharing-open-source. Availability and protocol may change. Before public distribution review the latest provider terms and branding, validate platform compatibility and obtain security review, especially of the standalone RS256 verifier. It accepts only the documented issuer, RS256 and exponent 65537. No live eligibility, commercial approval or security audit is implied.

</details>

---

<details>
<summary><strong>Run the tests and contribute</strong></summary>

Run the same offline checks as GitHub Actions in a virtual environment. The dialog tests use real Qt widgets with simulated Anki and ChatGPT responses. The package test checks the installable against the source files.

```sh
python -m pip install cryptography PyQt6
python test_workbench.py
python test_dialogs.py
python test_package.py
```

These checks use synthetic notes, temporary signing keys, a loopback callback and simulated OpenAI responses. They require no real account or deck. Run with assertions enabled.

Include OS, Anki version, reproduction steps and expected behaviour. Use synthetic notes. Keep sign-in URLs, personal decks, account settings and credentials out of issues and pull requests. Run the smoke tests before submitting changes.

</details>

[Evaluation guide](EVALUATION.md) · [AGPL-3.0-only](LICENSE) · Independent project unaffiliated with Anki and OpenAI.
