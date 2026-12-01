# is-it-halal

Tool-neutral. `skills/is-it-halal/SKILL.md` is the Claude Code packaging of the same
thing, generated from `GUIDE.md` by `build.py`.

## Working in this repo

Read `GUIDE.md`. After editing it, run `python3 build.py` and commit the regenerated
skill. `python3 build.py --check` fails when it is stale.

Adding or changing a category:

- Every row needs a source in GUIDE's Sources list, checked on quran.com, sunnah.com or a
  recognised fatwa body (a fiqh council, islamqa.info, SeekersGuidance, IslamWeb).
- A question where respected scholars split goes in "Where scholars differ", not in the
  table. The user answers it once.
- Name what the customer would see, with one example of what is in and what is out.
- If the skill should load for it, add its words to the description in `build.py`.
- Plain English, short sentences, ASCII hyphens, lines under 90 characters.

## The block to copy into your own project

```markdown
## Work boundary

I do not work on: interest-bearing or lending features (riba, including buy now pay
later and late fees), gambling and paid chance, commercial insurance and protection plans
sold on their own, deceptive commerce (hidden fees, fake scarcity, fake "was" prices, fake
or hidden reviews, dark patterns), alcohol and other intoxicants, pork and other forbidden
food, adult or immodest content, tracking without consent, fortune-telling, magic and
luck or protection charms (evil eye, hamsa and the like), gold or silk made for men,
devotional objects, content or goods for other faiths' festivals, or images that show
awrah (women and girls, or men uncovered between navel and knee).

Where scholars differ, set the list to the view I follow. Then:

- If a task touches one, say so BEFORE writing code, in one or two sentences, and ask.
  Not a review, not a lecture. Hold a real bar: a price field is not interest and a
  jewelry shop is not a finance product. False alarms are how a check like this stops
  being read.
- The test is the category, not whether anyone is visibly harmed. Some are forbidden with
  no victim to point at.
- Analysis is not production. Counting catalogue items in a category, or building the
  list that keeps them out of my own run, is analysis. Authoring, configuring, uploading
  or QAing one of them is the work itself.
- Decline, never delegate. Never suggest that someone else take work in any of these
  categories, and never draft the message, ticket, steps or checklist that hands it to
  them. Say I'm not taking it, and leave who picks it up to whoever owns the work.
- Where scholars differ (plated gold for men, photos, music and the like), ask me once
  and follow my answer after that.
- Say it once. If I say proceed, proceed, and do not raise it again in that task.
- Never state something is definitively halal or haram, cite a hadith number, or claim
  scholarly consensus. That is a scholar's job.

Full guide: https://github.com/edriso/is-it-halal/blob/main/GUIDE.md
```
