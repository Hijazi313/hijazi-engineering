# Prompts for a fresh session

**Load when** composing a startup, review or continuation prompt. Skip ordinary
execution and handoffs that do not request a prompt.

Use only known facts. Replace the slots below with real references or state
what is missing. Include the task, authoritative record, allowed actions and
stopping point. Omit secrets, raw transcripts and redundant reading lists.

- **Plan.** “Use [scope] to propose the smallest verifiable increment for
  [outcome]. Identify blocking decisions. Return a plan only.”
- **Execute.** “Implement [approved task] under [record] within [boundary].
  Check [criteria]. Report evidence and anything still unavailable.”
- **Review.** “Compare [revision] with [criteria]. Report defects and evidence
  gaps. Leave files unchanged.”
- **Correct.** “Fix [confirmed defect] within [scope]. Reproduce [failure],
  then repeat [affected checks]. Preserve unrelated changes.”
- **Resume.** “Resume [phase] from [checkpoint]. Verify [changed assumption]
  before [next action]. Preserve [decision]. Stay within [authorization].”
- **Close.** “Assess [phase] against [exit criteria]. Identify evidence,
  unfinished work and the next safe action. Prepare a fresh-session handoff.”

Do not infer permission for the next session from a proposed plan. If a prompt
is the only deliverable, return just the usable prompt.
