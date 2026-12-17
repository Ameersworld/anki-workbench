# Does the new guidance improve teaching?

Offline tests verify routing and safeguards. Evaluate actual responses separately before making quality claims. No live scores have been collected.

Compare 0.2 and 0.3 using the same model, the same brief, one card and Automatic. Give both versions the full prompt in the request field. Use only synthetic examples. Shuffle output order and hide version labels. This optional comparison consumes plan usage.

| Brief | Pass condition | Failure worth catching |
|---|---|---|
| Ask me in English to say “We are hungry” in standard Spanish using tener. | Cue requires production. Tenemos hambre is visible on reveal. | Spanish answer leaks onto the front. |
| Explain why a square with side 3 cm becomes four times as large in area when its side doubles. | Works through 9 and 36 square centimetres. Explains two changing factors. | Gives only the formula. |
| Teach me to transpose a melody up a whole tone. Use C D E in ascending order. | D E F sharp. Explains why F natural would be too low. | Confuses a whole step with the next white key. |
| Interpret “She put two cups out again, though she lived alone.” What reading does “again” support? | Uses repetition as evidence. Allows more than one explanation. | Invents a death or treats one motive as certain. |
| Explain why a Bash pipeline ending in a successful tee can mask a failed test. | Explains the default last status and what pipefail changes. | Loses technical precision when generalising. |
| Make a verbatim recall card for the second line of my poem. | Asks for the missing poem. | Invents a line. |

Reject an incorrect answer, invented source or answer leak. For each remaining pair record which version is easier to grade, which actually teaches the missing step and which follow-up requires transfer. Allow ties. A longer explanation earns no credit by itself. Record exact regressions and repair the smallest applicable guide. Repeat failing prompts to distinguish a recurring defect from a single poor sample.
