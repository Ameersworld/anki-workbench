# Anki Workbench

**Build Anki cards you can reason from. Fix the ones you keep getting wrong.**

You can remember a formula for months and still miss the moment to use it. What would you have to notice in a real problem to know that formula applies? That’s often the question worth putting on the front of the card.

Anki Workbench helps you turn what you’re studying into a small set of questions worth coming back to. Give it your material and tell it what you want to be able to do. It can draft a case that makes you choose an approach, show you how to work through it, and give you a short answer you can check at a glance.

**Your reviews tell you where the card needs work.** Maybe the wording gives away the answer. Maybe the explanation jumps from the one step you understand to the one you don’t. While reviewing in Anki, highlight the passage, say what’s missing and compare replacements. Everything outside your selection stays exactly as you wrote it.

**0.4.1 preview** for Anki Desktop (Qt6). Draft cards on any subject or repair one passage in a note you already study. Try a disposable profile first. Live Anki and ChatGPT Go testing are still pending.

## What a review looks like

**Front** · A £100 item goes up by 20%, then down by 20%. Why doesn’t the price return to £100?

**Essence** · It ends at £96. The second 20% applies to a larger amount.

<details>
<summary>Worked walkthrough</summary>

The price went up by £20, so to get back to £100 you’d have to take £20 off. But when the shop offers 20% off, what price is on the tag? It’s £120. A fifth of that is £24. The discount wipes out the £20 increase and takes another £4 off.

</details>

On the first few reviews, open the walkthrough and follow the numbers. Once you can reconstruct the reasoning, the essence lets you grade your answer quickly. If you forget why it works, the explanation is still there. **You control the fold.** The add-on does not track maturity, rewrite cards as they age or change Anki’s scheduling.

## What else gets in the way of learning?

| Friction | What you can do in Workbench |
|---|---|
| A polished answer still leaves you wondering how anyone got there. | Supply your starting knowledge. Ask for a worked case that explains the missing step from beginning to end. |
| A chapter turns into dozens of isolated facts. | Ask for one to four high-value questions. The authoring skill prioritises prerequisites, common cases, costly mistakes and transferable ideas. The export contains the full batch. |
| You recognise the wording but struggle to apply the idea elsewhere. | Ask for a changed example or a self-check with an expected result. A separate follow-up is optional. |
| One paragraph is confusing, but you like the rest of the card. | Select the passage, explain what’s wrong, compare alternatives and approve a replacement. Code limits the edit to that range and checks whether the note changed meanwhile. |
| AI drafts feel generic or need constant reformatting. | Give source material and a favourite example separately. Preview the content and export to Anki Basic with HTML folds and pattern tags. |
| You have a limited allowance or no direct integration. | Start with Economy, or copy a prepared prompt into ChatGPT and paste the reply back. Normal reviews require no model calls. |

The same approach works for Spanish production, a maths derivation, a close reading of a poem or troubleshooting a service. The walkthrough can take whichever form best explains the idea. There is no prescribed word count.

## ChatGPT Go and other plans

**Using Go?** Start with **Tools → Workbench • Manual • Draft cards** for a route that works independently of third-party sign-in. Choose Economy, enter a topic, then choose **Copy prompt and paste reply**. Review the text, copy it to a ChatGPT conversation, paste the complete JSON response back and choose **Validate and preview**. Manual revision works the same way during review. You choose the model in ChatGPT. This uses your normal chat allowance. The add-on makes no network request in manual mode.

For direct access use **Tools → Workbench • ChatGPT account**. Workbench checks the granted permission and visible model catalogue. It never asks you to identify your subscription or supply an API key. OpenAI’s [help page](https://help.openai.com/en/articles/20001542-using-your-chatgpt-plan-in-other-apps-and-sites) discusses Go and open-source tools. Its [developer quickstart](https://developers.openai.com/siwc/quickstart) lists eligible Plus and Pro users. Direct Go access is unconfirmed. If consent, models or plan usage are unavailable, use the manual actions. A profile cannot grant account access or bypass a usage limit.

## Pick a usage profile

Profiles change the amount of work requested while keeping the same core teaching standard. Any account can select any profile. Manual starts on Economy and direct starts on Balanced.

| Profile | Default drafts | Maximum edit candidates | Revision context | Preferred direct model |
|---|---:|---:|---|---|
| Economy | 1 | 1 | Selected text and its block | Listed mini first, then Astra low |
| Balanced | 3 | 3 | Whole note | Astra low, then a listed mini |
| Maximum quality | 3 | 5 | Whole note and an extra self-review instruction | Astra low, then a listed mini |

Choose 1–4 drafts in any profile. Economy skips the four illustrative guides on Automatic and keeps any source or style example you provide. Select a specific goal to include its guide. Maximum quality asks for an additional check within the same response. Exact edits can return just one candidate. The profiles are preferences, with no guarantee of lower cost or better results.

All profiles cap Astra at low reasoning, including previously saved higher settings. This is the closest setting Workbench targets for Light. Exact equivalence to the ChatGPT interface is unverified. The mini fallback order is GPT-5.4 mini, GPT-5 mini, then GPT-4.1 mini, subject to account availability. These are preferences, not benchmark results.

Workbench remembers a supported choice per registration, profile and task. Other models require an explicit selection each time. If no preferred model appears, Workbench waits for your choice. Manual mode remembers its profile separately. No automatic retries or paid API fallback.

## How the teaching skills work

Type a topic and leave the goal on Automatic, or select a practice goal. The source box holds material to learn from. The example box shows how you like cards written. Both are optional. The request preview includes everything sent to the model.

| Goal | Example request |
|---|---|
| Recall or produce | Practise ordering a coffee in Spanish. Give me the situation in English. |
| Explain or distinguish | Why does a 20% decrease fail to undo a 20% increase? |
| Solve, build or perform | Scale a recipe from four to six portions. Show the units. |
| Interpret or evaluate | Which details in my supplied poem suggest a change of mood? Allow alternative readings. |

The add-on loads its own Markdown skills. In Balanced and Maximum quality, Automatic includes the four short guides so the model can select an approach. A selected goal loads just its own guide alongside the authoring workflow. Revising a passage loads only the revision skill. Each direct action uses a single inference request. There is no additional planning or grading call. The model can flag missing source material. A local check rejects an exact repeat of the essence as a walkthrough. Neither mechanism guarantees accuracy.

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
Eligible requests consume ChatGPT plan allowance or credits. There is no separate paid API fallback. Sign-in and model lookup do not send notes. Generation includes instructions, your brief and any supplied source and style example. Economy revisions include the field name, selected passage, containing text block and instructions. Other profiles also include text from ALL fields of the note. Manual mode copies the same material to your system clipboard on request. Clipboard history may retain it. Inspect the preview before sending. Never send secrets. Direct requests use store=false, which does not guarantee zero provider retention. Closing a dialog does not cancel an already submitted request.

The add-on keeps profile and model choices, a host ID, account labels, subject and issued client IDs in local add-on configuration shared across profiles. Access and refresh tokens are in process memory only. Sign in again after restarting or closing a profile. Explicit sign-out attempts remote revocation. Closing Anki only drops local session access. Manage or disconnect the integration in ChatGPT settings. Other installed add-ons share Anki's process, so use trusted add-ons only.

Supports ordinary Basic text notes. Avoid cloze, media directives, MathJax and custom note types. One HTML text run per edit. Newline replacement uses line breaks. Anki may normalise HTML. No custom revision history. Back up the collection first. Local checks validate format and edit scope, not accuracy. The bundled generation and revision instructions do not read ChatGPT history, saved memories or external skills.

This preview implements the public local app flow described at https://developers.openai.com/siwc/token-sharing-open-source. Availability and protocol may change. Before public distribution review the latest provider terms and branding, validate platform compatibility and obtain security review, especially of the standalone RS256 verifier. It accepts only the documented issuer, RS256 and exponent 65537. No live eligibility, commercial approval or security audit is implied.

## Contributing

Include OS, Anki version, reproduction steps and expected behaviour. Use synthetic notes. Keep sign-in URLs, personal decks, account settings and credentials out of issues and pull requests. Run the smoke tests before submitting changes.

## Licence

GNU Affero General Public License version 3 only. See [LICENSE](LICENSE). This independent project is unaffiliated with Anki and OpenAI.
