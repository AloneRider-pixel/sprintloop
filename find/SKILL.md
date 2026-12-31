# find

Take a repo and a claim, and produce one verified finding: a defect with a line, a reproduction,
and a test that fails before the fix and passes after.

This is the skill that turns the other stages into a result. Scope decides what is in play, plan
decides the order, build writes the patch, review reads the code, qa records the run, ship opens
the PR. `find` is the one that answers the question "what is actually wrong here" and proves it.

## When to use it

- You have a repo and a suspicion: a claim in the README that may not hold, a function that looks
  wrong at an edge, a bug report you want to confirm before touching anything.
- You are about to write a fix and want the failing test first.
- You are about to report a defect to somebody and want evidence rather than a reading.

Do not use it to collect a list of nits. One finding that is proved beats ten that are suspected.

## Inputs

- A repo at a commit. Record the commit before you start; every claim in the finding is about
  that commit.
- A target: a claim ("the record is scored forward-only"), an area ("the direction comparison"),
  or an issue number.

## Steps

1. **Read the target where it is produced.** The claim lives in a doc, a route, a template or a
   test; the behaviour lives in the function that computes it. Find the function. Write down its
   path and line.
2. **Write the smallest failing test before changing anything.** One assertion, the real input,
   the behaviour you expect, and a failure message that says what you saw instead.
3. **Run it and read the failure.** Confirm it fails for the reason you claim, not because of an
   import, a missing fixture or a typo. A test that fails for the wrong reason proves nothing.
4. **Decide whether it is a defect or a design choice.** If a docstring, a comment or a test says
   the behaviour is deliberate, it is not a defect. Say so and stop.
5. **Make the smallest fix** that satisfies the test and changes nothing else. If the fix needs
   three files, check that the defect is really one defect.
6. **Run the new test, then the tests nearest the change.** The new test must pass, and the
   existing ones must still pass. Record both outputs.
7. **Write the finding**: commit, file:line, what the code does, what it should do, the failing
   output, the patch, the passing output, the tests you ran, and what you did not run.

## The rule that catches the most

**When a value exists in two places, find out which one runs before you claim a consequence.**
A fallback that disagrees with the thing it falls back from is a consistency defect. A live path
that disagrees with a dead one is a product defect. The same diff is either trivial or serious
depending on which, and you cannot tell from the function you are reading: you have to read the
call site, and every other place the value is computed.

Learned the hard way: a fallback in one module used a strict comparison where the canonical
computation stored the same flag with a tie-as-up rule. The fallback lost every tie, which read
like a product bug that made the model look worse than it was. Then the call site showed the
fallback prefers the stored flag, and every evaluated row already used the canonical rule. The
defect was real and small; the consequence was invented.

## Two more that cost a merge

**"The nearest tests pass" is a statement about the suite, not about the change.** The failure
mode is not laziness, it is that the work was done and the evidence was real and it was evidence
about a different artefact than the one being shipped: "I ran it locally, saw it pass, and
reported the change as tested without checking that the test was in the branch." The only proof a
test is in the branch is the file list on the pull request: two files, one of them under `tests/`.
Check the file list, not your memory of running it locally. The same rule holds wherever a build
and a shipment are separate artefacts: the manifest sha for a lane's config, the file list for a
publish. What you built and what you shipped are two things, and the pointer between them is what
gets skipped.

**A one-direction title hides a two-direction diff.** Write the blast radius as a table of the
inputs, mark every cell that moves, and say which way each one moves. A change that is right can
still move a number down, and the reader needs to know that before they merge, not after.

## Output

One finding record, in this shape:

    commit:   <sha>
    where:    <path>:<line>
    what:     one sentence, the behaviour that is wrong
    evidence: the failing test and its output, before the fix
    fix:      the patch, and why it is the smallest one
    verified: the new test passing, the nearest tests passing, what was not run
    verdict:  defect | design choice | inconclusive, and why

## Stop conditions

- The test fails for a reason other than the defect: fix the test, do not touch the code.
- The behaviour is documented as intended: record it as a design choice and stop.
- The fix turns out to need a redesign: stop and report the finding without the fix. A proved
  finding with no patch is a useful result; a guess with a patch is not.

## What not to do

- Do not report a finding you have not reproduced.
- Do not run the whole suite as a substitute for the nearest tests; run the nearest tests, and say
  which ones you ran.
- Do not edit the repo you are reading from unless the task says to fix it. `find` is read-first.
