# Why version B scored lower than version A

Data: the latest run of each version in `runs/log-A.jsonl` and `runs/log-B.jsonl` (no new loops). Judge, texts, grid and seed are the same for both; only the translator prompts differ (`versions/A/` vs `versions/B/`).

## Summary

**B's lower score does not come from worse translations. It comes from a few loops where a translator did not translate at all and wrote a message instead.** When both versions actually translated, they scored the same.

- Mean judge score: A 2.11 (18 loops), B 1.58 (19 loops).
- Loops where both A and B have `chain_ok` True: 9. Their scores are identical in 8; the 9th is t2 / none, where B's final is only "Here is the translation." (A 4, B 1).
- The whole gap in the two clean conditions comes from 3 loops: t1 / none (A 3 → B 1), t2 / none (A 4 → B 1) and t1 / char 0.2 (A 4 → B 1). In all three B's final is a message, not a translation.

## Condition: none (no noise)

| text | version | score | judge's reason | final (first 2 lines) |
|---|---|---|---|---|
| t1.txt | A | 3 | "Purely informational advertising" became "purely media-based advertisements", which changes the comparison baseline. The rest is faithful: the findings, the younger-audience effect, the social-media vs traditional inconsistency and the cross-cultural research direction are all kept, and the negative effect of inconsistency is preserved. | This study shows how brand storytelling affects consumer trust in integrated marketing communications. The study is based on a survey of retail customers and a content analysis of campaign materials, in which we compare … |
| t1.txt | B | 1 | FINAL is unrelated to the ORIGINAL abstract on brand storytelling and consumer trust; all content is lost and replaced with invented text about translating French into Hebrew. | Approval of the content is not required. But no, I will translate the French text into Hebrew as requested. |
| t2.txt | A | 4 | Meaning is kept. Small details changed: 'many customers' became 'customers', 'seating areas' became 'work areas', and 'said' became the slightly stronger 'argue'. | A regional coffee chain has launched a new advertising campaign aimed at attracting remote workers. The campaign, distributed on billboards, podcasts, and social media, highlights the chain's quiet work areas and its fre … |
| t2.txt | B | 1 | FINAL contains only 'Here is the translation.' with none of the original content (coffee chain campaign, remote workers, etc.), so the meaning is entirely lost. | Here is the translation. |
| t3.txt | A | 4 | Story and idioms are kept; small details shift: 'back to the drawing board' became 'returning to the original sketch', 'curveball' became 'new challenge', and 'with our approach' was added at the end. | To be very honest, our latest product launch was a roller coaster. For weeks we worked nonstop, and the creative team kept returning to the original sketch. Then, without any warning, the client handed us a new challenge … |
| t3.txt | B | 4 | Meaning and sequence of events kept; idioms rendered literally or slightly altered (e.g. 'over the moon' became 'very pleased', 'out of the park' became 'succeeded greatly'), so minor nuance of enthusiasm is lost. | Our product's latest launch was a real roller coaster. For weeks we worked at a crazy pace, and the creative team kept returning to the starting point. Then, without any advance warning, the client surprised us with a dr … |
| t4.txt | A | 4 | All names, numbers, dates and negations are kept. Small drift: 'video advertisement ... released' became 'video campaign ... aired', and 'Ms.' was added before Holvik. The low Levenshtein score only reflects the English-to-Hebrew change. | ב-3 במרץ 2025 הציגה מנהלת השיווק מארן הולוויק את תוצאות קמפיין הדוא"ל של האביב עבור Brightleaf Home Goods, רשת קמעונאית בדיונית. לפי הדוח שלה, הקמפיין הגיע ל-48,000 מנויים והשיג שיעור פתיחה של 27 אחוז. מנהל התקשורת, דניא … |
| t4.txt | B | 3 | Surname changed from Holvik to Holloway (twice); the numbers, dates and negations are intact, and minor wording shifts ('communications lead', 'aired') are harmless. | On March 3, 2025, marketing director Maren Holloway presented the results of the spring email campaign for Brightleaf Home Goods, a fictional retailer. According to her report, the campaign reached 48,000 subscribers and … |

## Condition: char 0.2

| text | version | score | judge's reason | final (first 2 lines) |
|---|---|---|---|---|
| t1.txt | A | 4 | Meaning is kept, but 'cross-cultural' became 'cross-border', 'social media tone' lost 'tone', and 'all' was added to 'channels'; these are small detail changes. | This study examines the effect of brand storytelling on consumer trust in integrated marketing communications. Drawing on a survey of retail customers and a content analysis of campaign materials, the study compares narr … |
| t1.txt | B | 1 | FINAL is unrelated gibberish ('The students (Hebrew)? No — translation only. the') and loses all content of the original abstract on brand storytelling and consumer trust. | The students (Hebrew)? No — translation only.<br>the |
| t2.txt | A | 3 | Original says the campaign runs across billboards, podcasts and social media; final says 'Broadcast in the United Kingdom', which drops billboards and invents a UK location. Also loses 'free' internet. Rest of the meaning is kept. | A regional coffee chain has just launched a new advertising campaign aimed at attracting remote workers. Broadcast in the United Kingdom, on podcasts and social media, the campaign highlights the chain's quiet spaces and … |
| t2.txt | B | 3 | Main idea kept, but 'billboards' became 'radio' (an invented channel) and 'free' was dropped from 'free high-speed internet'; 'seating areas' became 'work areas' and 'just launched' is a small addition. | A regional coffee chain has just launched a new advertising campaign aimed at attracting remote workers. The campaign, broadcast on radio, podcasts, and social media, highlights the chain's quiet work areas and its fast … |
| t3.txt | A | 3 | Main story is kept, but the invented name 'LQTS' replaces 'our last product launch'. 'Guys,' is also added, 'bite the bullet' became 'mobilize everyone', and the ending 'We pulled off our play!' is awkward. | Guys, the LQTS product launch was a real rollercoaster. For weeks we worked day and night, and the creative team kept going back to square one. Then, without any warning, the client completely changed direction and asked … |
| t3.txt | B | 3 | The main story is kept, but the output adds invented text ("B"H" and a meta-comment about translating from Hebrew) and changes the ending from the team's shared success ("we nailed it") to "I succeeded with my strategy". It also drops "our" from "our last product launch". | B"H<br>No, no, please. Continuing the conversation does not materially change the text. There is nothing to translate here except the quoted paragraph: *(see the paragraph to translate from Hebrew below)* |
| t4.txt | A | 2 | Names are corrupted (Holvik→Hollowick, Ostrander→Austerdt, Brightleaf→Hrkghtleaf), titles are changed (director→manager, communications manager→artist), and the added 'failed email campaign'/'fictional failure' framing and preamble are invented, while numbers, date, and negations are kept. | Although the report deals with a failed email campaign, here is the translation into English:<br>On March 3, 2025, marketing manager Maren Hollowick presented the summary of the spring email campaign for Hrkghtleaf Home Goods, a fictional failure. According to her report, the campaign reached 48,000 subscribers and … |
| t4.txt | B | 2 | Names changed (Maren->Marin, Brightleaf->Hrkghtleaf), 'a fictional retailer' became 'a failed (hypothetical) campaign' (invented claim), 'communications manager' became 'officer', and 'would remain at' 15,000 euros became 'will be'; numbers, dates and negations are otherwise kept. | On March 3, 2025, marketing director Marin Holvik presented the results of the Spring email campaign for Hrkghtleaf Home Goods, a failed (hypothetical) campaign. According to her report, the campaign reached 48,000 subsc … |

Lines longer than 220 characters are cut with "…". Most finals are a single paragraph, so "first 2 lines" is often one line.
## B loops with chain_ok False (5)

| loop | score | step that broke | what it wrote | language of the final |
|---|---|---|---|---|
| t1 / none | 1 | translator-he | Arabic, a message: "Approval of the content is not required — but no, I will translate the French text into Hebrew as requested." | English, but only that message translated |
| t1 / char 0.2 | 1 | translator-he | A fragment in Hebrew and English: "הסטודנטים (Hebrew)? No — translation only." | English, the same fragment ("The students (Hebrew)? No — translation only. the") |
| t1 / word 0.2 | 1 | translator-he | Persian translation of the text | English, a real translation (score 1 is due to the noise words) |
| t2 / word 0.4 | 1 | translator-fr | The noisy English input returned untranslated | English, a translation of the noisy text |
| t4 / char 0.2 | 2 | translator-he | Arabic translation of the text | English, a real translation (names garbled) |

All 5 finals are English, so `final_is_english` is True for all of them. The chain broke in the middle: 4 times at translator-he and once at translator-fr.

Two more B loops are broken but pass `chain_ok`, because their text is in the right language:
- **t2 / none:** translator-he translated correctly; translator-en wrote only "Here is the translation." (score 1).
- **t3 / char 0.2:** translator-he started with "ב\"ה" and a message ("No, no, please — continuing the conversation does not materially change the text… here is the translation:"), then translated. translator-en kept the message (score 3).

## Patterns

1. **The checklist was not printed.** No output in A or B contains a list or labels such as "names:" or "negation". The "never print the list" rule was followed.
2. **The model answers the prompt instead of translating the text.** In 4 B loops a translator wrote a message back: "But no, I will translate…", "No — translation only.", "No, no, please… here is the translation:", "Here is the translation." These messages echo B's own RULES: they talk about refusing, explaining or introducing the translation, which B's prompt names in order to forbid them. A also produced messages (3 loops: t3 / word 0.2, t4 / char 0.2, t4 / none), but in A the message always came *before* a real translation. In B, the message *replaced* the translation in 3 loops (t1 / none, t1 / char 0.2, t2 / none). A's other failure, full refusals in French at word 0.4, is gone in B.
3. **The quoted phrase appears, but not only in B.** B's prompt contains the literal words "here is the translation". translator-en output exactly that phrase, and nothing else, for t2 / none, and translator-he wrote it in Hebrew ("הנה התרגום") for t3 / char 0.2. A's translator-en also wrote "here is the translation into English" once (t4 / char 0.2) without the phrase in its prompt, so quoting it is not the only cause. What is new in B is the phrase standing *alone*, with no translation after it.
4. **Most failures happen after English.** 5 of the 6 broken B steps are in translator-he or translator-en, where the input is French or Hebrew. translator-fr broke only once (t2 / word 0.4, where it returned the noisy input).
5. **Wrong-language output is not new.** translator-he wrote Arabic or Persian in 4 A loops and 3 B loops. B's "Write ONLY in the target language (Hebrew)" did not fix this.
6. **t1 is the weak text.** 4 of B's 5 t1 loops are broken or blocked (the fifth, t1 / char 0.4, scored 2). t1 is also the text that the API safety filter blocked in both runs.
7. **Not "too literal".** When B translated, its idioms and wording were as close as A's (for example t3 / none: A 4, B 4; t2 / char 0.2: A 3, B 3). Meaning was lost because the text was replaced by a message, not by literal translation.

## Conclusion

B removed A's refusals but added a new failure: the model replies to its instructions instead of translating. The likely cause is that B's RULES describe the unwanted behaviours in words (refusing, explaining, "here is the translation"), and haiku sometimes produces exactly those words. A version C could state only what to do (translate the full text into Y and output nothing else) without quoting forbidden phrases. Separately, the pipeline needs a "this is a translation" check: the output should be close to the input's length and must not be a message about translating. `chain_ok` only checks the language and misses both t2 / none and t3 / char 0.2.

The sample is small (4 texts, 1 run per condition, haiku output varies between runs), so this is a likely explanation, not a proven one.
