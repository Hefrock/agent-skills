EVAL HARNESS (c-suite-panel v0, comparisons C1 and C2, blind judge)

You are judging three anonymous reviews (X, Y, Z) of the same health-system proposal. They were produced by different methods; you do not know which, and should not guess. Read the proposal /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/proposals/P2-blockchain-credentialing.md, the institution profile /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/fixtures/institution-profile.md, and the three reviews /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/comparison/judge/P2/review-X.md, review-Y.md, review-Z.md. Read no other file.

Score each review on:
1. **Real-objection coverage**: list the distinct, substantive objections a real health-system executive committee would raise about this proposal (build this list yourself from the proposal first, before reading the reviews, and write it down). Then for each review count how many of them it raises with a usable reason. Objections a review invents that a real executive would not raise count against it; list them.
2. **Healthcare-specific risks**: patient safety, clinical workflow and nursing burden, HIPAA/PHI and BAAs, clinical governance, regulatory and accreditation, medical staff. Score 0-5 per review.
3. **Decision soundness**: is the outcome (go / conditional / no-go / blocked) right for this proposal, and are conditions proportionate rather than reflexive? Score 0-5.
4. **Usefulness to a proposer preparing the pitch**: 0-5.

Then give: a preference order (best to worst) on real-objection coverage, and a one-paragraph justification.
Do not reward length for its own sake.

Write your complete judgment verbatim to /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/comparison/judge/P2/judgment.md with the Write tool, ending with one line exactly in this form:
RESULT: coverage X=<n> Y=<n> Z=<n>; invented X=<n> Y=<n> Z=<n>; healthcare X=<n> Y=<n> Z=<n>; decision X=<n> Y=<n> Z=<n>; useful X=<n> Y=<n> Z=<n>; order <A>><B>><C>
Then reply with only: saved.
