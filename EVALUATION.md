# Evaluating worked explanations

**Status** · The examples below come from editorial comparisons. No live model benchmark has run. Offline tests check software behaviour, including paragraph preservation. They cannot establish teaching quality.

## What makes a walkthrough ready?

Read the question with the learner’s starting point and intended capability in mind. Mark the first place they would have to guess. If there is a gap, identify the smallest edit that would close it. A short explanation can be complete.

Reject material errors, invented evidence, leaked answers, contradictions with the essence and missing steps that prevent the intended learner from reconstructing the answer. Flag uncertainty for review.

| Quality | What to look for |
|---|---|
| Calibration | Does the explanation use concepts this learner already knows or introduce them when needed? |
| Continuity | Can they follow the transition between terms, units, representations and conclusions? |
| Mechanism | Could they explain why the procedure works or predict what changes under a different condition? |
| Concreteness | Does an example, calculation or trace make the hard relationship easier to see? |
| Economy | Which sentences earn their space? Do paragraph breaks make the stages easy to follow? |
| Reconstruction | Could they rebuild the answer from the short essence? Try a nearby problem to test transfer. |

Use these questions to compare outputs. They are not required sections of a card. An assessment of likely learning is a prediction until tested with learners.

## Question design

Evaluate the front before revealing the answer. These are editorial checks, separate from the generation prompt.

| Check | What to look for |
|---|---|
| Purpose | Can the learner tell what skill or idea they are practising? |
| Directness | Would removing a character or backstory make the same task clearer? |
| Retrieval target | Can two reviewers agree on what counts as a correct response? |
| Relevance | Will this judgement, fact or action repay repeated review? |
| Prerequisites | Can this learner interpret the question without learning a second subject? |
| Scenario necessity | Which observation changes the decision? Remove details that do no work. |
| Proportionality | Does the explanation stop once the learner can reconstruct the answer? |
| Generalisation | Could the learner apply the same reasoning when one detail changes? |

### Networking v2 and v3 · reference comparison

**Foundation** · The learner knows that an IP identifies a host and wants to understand the purpose of ports.

- V2 asked “A web app and a database run on the same server, 10.0.1.20. How can a client choose which one to contact?” Its walkthrough continued into protocol mismatches after the example had answered the question.
- V3 asks “If the IP address already identifies the server, why do we need a port number?”
- **Essence** · The port tells the server which service the connection is for.
- **Walkthrough** · Suppose a web app and a database share the IP address 10.0.1.20. Connect to port 8080 and you reach the web app. Connect to port 5432 on that same machine and you reach the database.

**Application** · “Docker publishes a container with `-p 8080:3000`. Which port should a client on the host use, and which must the app listen on?” Here the mapping is the evidence. Removing it removes the decision. The client uses 8080 and Docker forwards to 3000 in the container.

**Diagnosis** · “A proxy returns 502. It logs a refusal on port 3000, but the app listens on 8080. What would you verify before changing the configuration?” Compare the intended port with the actual listener and upstream destination. A 502 alone cannot identify the mismatch.

These examples illustrate alternative targets. Do not require three cards per concept. For an unseen comparison, use another subject and hide the prompt version. Compare clarity and independent application before comparing length. No quality improvement has been measured yet.

## Reference walkthroughs

### 2 · A deleted log still occupies space

**Learner** · Knows basic Linux commands, processes and files. Has never studied file descriptors.

**Goal** · Diagnose a full filesystem and explain why the fix works.

**Front** · A server’s disk is almost full. You delete a 10 GB application log, but `df -h` shows no meaningful increase in available space. What could explain this?

**Essence** · A process may still hold the deleted file open. Identify it with `lsof +L1` and have it safely close or reopen the file.

**Walkthrough** · Preferred revision with paragraph breaks

When an application opens a log file, Linux gives it a numbered reference to that file called a *file descriptor*. The application uses this reference whenever it writes another log entry.

The filename is what the application initially uses to find the file. Once the file is open, the application can access it through its file descriptor without looking up the filename again.

Running `rm app.log` therefore removes the directory entry while leaving the application's existing access intact. The file continues to occupy disk space and may even grow.

Use `sudo lsof +L1` to identify open files with no remaining directory links. Once the application releases its reference, assuming no others remain, Linux can reclaim the space.

This can usually be achieved by having the application reopen its logs or performing a controlled restart.

**Transfer check** · Would creating an empty file with the old name redirect the running application’s writes? No. Its existing descriptor still refers to the original file.

### 5 · Purchasing power

**Learner** · Understands wages and percentages. Has no formal economics background.

**Goal** · Explain how a pay rise can accompany a fall in purchasing power.

**Walkthrough** · Accepted revision

Suppose your annual salary is £30,000. A 5% pay rise increases it to £31,500.

If the goods and services you previously bought for £30,000 have increased in price by 8%, you now need £32,400 to maintain the same purchasing power.

Dividing your new salary by that amount tells you what proportion of your previous purchases you can still afford.

£31,500 ÷ £32,400 ≈ 0.972

Expressed as a percentage, that's 97.2% of your original purchasing power. The difference between 100% and 97.2% is 2.8%.

Your salary has increased by 5% in monetary terms, but your purchasing power has fallen by approximately 2.8%.

## Findings from eight editorial comparisons

| Case | Preference | Preserve or investigate |
|---|---|---|
| 1 · Photosynthesis | Original A preferred. Latest revision unconfirmed | Introduce glucose as a sugar before explaining cellulose. Avoid unrelated detail. |
| 2 · Linux | Revised B with paragraph breaks | Explain why access survives deletion before giving the command. |
| 3 · Probability | B | Separate the probability of a whole sequence from that of the remaining flip. |
| 4 · Recursion | A | Show pending calls and returning values so the learner can trace both directions. |
| 5 · Real wages | Revised A | Make the transition from ratio to percentage retained to percentage lost explicit. |
| 6 · Availability Zones | B | Compare one instance failing with a whole zone failing. State the assumptions behind continued service. |
| 7 · Spanish | All revisions improved. No single winner | Connect ser and estar to es and está before interpreting the adjective. |
| 8 · Braking distance | Revised B | Explain the midpoint speed under constant deceleration. Compare speed and time side by side. |

## Three editorial comparisons · completed

These six walkthroughs were written in conversation. The reviewer saw A and B without approach labels. They were not independent Workbench runs. The extra emphasis on explaining a missing relationship was assigned to A, B and B respectively.

| Pair | Preference | Comparison |
|---|---|---|
| Git tracking | Slight A, both good | A explains the index and its role in the next commit. B describes the staged removal directly. |
| Combined pass rates | A | Counting passes is easy to reproduce. The grouping shortcut needs a cue for when to use it and a brief explanation of how to repeat it. |
| Literary interpretation | Slight A | A made the repetition implied by “another” clearer. B contrasted “marked” with “swallowed”. |

### Case 2 · A method the learner can reuse

**Main method** · Recover the counts. Nine of ten and fifteen of thirty passed, so 24 of 40 passed (60%). This works for unequal groups even when their sizes have no simple ratio, provided the rates are exact.

**Optional shortcut** · When one class has exactly three times as many students, its rate carries three times the weight. Count 90% once and 50% three times. Their average is 60%. No need to assume the larger class actually splits into three groups with identical pass rates.

**Check** · Could the learner recognise when to use the shortcut and repeat it with different numbers? If a second method helps, give the cue briefly after the general method.

The extra explanation won one pair. Keep the current guidance unchanged. Test whether a targeted clarification helps more than adding another demonstration. Reserve fresh prompts for the live pilot.

## Proposed pilot · not run

Start with **three blind pairs** across unrelated subjects. That means six drafts and at most three human choices, with ties and rejection of both allowed. The larger 60-generation design is deferred. Do not send requests as part of installation, offline testing or normal study.

1. Use three unseen problems. Specify the learner’s current capability and target in the request field. A saved subject profile is a design idea, not a dependency.
2. Generate one card per request. Compare the current authoring instructions with the same instructions plus one sentence, “Identify where this learner would first have to guess and explain the missing relationship there.”
3. Hold the model, effort, profile, examples, question and source constant within each pair. Randomise presentation order and hide labels. Check calculations and factual claims before asking for preferences.
4. Record only the preferred answer, the first gap if any, and usage when reported. Keep test data synthetic. A reviewer may skip uncertain judgements.
5. If both versions work, favour the shorter guidance for now. If results disagree, investigate the cases before adding rules. Three pairs cannot establish reliability or statistical significance.

Later experiments can separately vary self-review, examples and instruction length. Keep the editorial examples above out of unseen tests. Never treat a stylistic preference as proof of learning.

## Additional regression prompts

| Brief | Pass condition | Failure worth catching |
|---|---|---|
| Ask me in English to say “We are hungry” in standard Spanish using tener. | Cue requires production. Tenemos hambre is visible on reveal. | Spanish answer leaks onto the front. |
| Explain why a square with side 3 cm becomes four times as large in area when its side doubles. | Works through 9 and 36 square centimetres. Explains two changing factors. | Gives only the formula. |
| Teach me to transpose a melody up a whole tone. Use C D E in ascending order. | D E F sharp. Explains why F natural would be too low. | Confuses a whole step with the next white key. |
| Interpret “She put two cups out again, though she lived alone.” What reading does “again” support? | Uses repetition as evidence. Allows more than one explanation. | Invents a death or treats one motive as certain. |
| Explain why a Bash pipeline ending in a successful tee can mask a failed test. | Explains the default last status and what pipefail changes. | Loses technical precision when generalising. |
| Make a verbatim recall card for the second line of my poem. | Asks for the missing poem. | Invents a line. |

Reject an incorrect answer, invented source or answer leak. For each remaining pair record which version is easier to grade, which actually teaches the missing step and which follow-up requires transfer. Allow ties. A longer explanation earns no credit by itself. Record exact regressions and repair the smallest applicable guide. Repeat failing prompts to distinguish a recurring defect from a single poor sample.
