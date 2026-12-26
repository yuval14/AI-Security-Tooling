# Formal demonstration: bounded guard safety and preservation

## Scope and mathematical definitions

Let P = {edge, direct, local}. Let B = {0,1}. The domain D = P x B^6 contains exactly 192 states. The six Boolean variables are authentication a, authorized role r, same tenant t, valid object o, valid request q, and verified target match m. This deliberately abstracts these independently supplied predicates; it does not establish their correctness in a real system.

Define legitimacy L(s) = a AND r AND t AND o AND q. The vulnerable baseline effect E0(s) = q. The proposed abstract patched effect E1(s) = m AND L(s). A forbidden effect is an effect when L(s) is false. No activation/effect when m is false is part of the abstract specification.

## Theorem (exact over D)

For every s in D:
1. E1(s) implies L(s) AND m (safety and activation binding).
2. If L(s) AND m, then E1(s) = E0(s) = true (benign preservation).
3. If NOT L(s) AND E0(s) AND m, then NOT E1(s) (scoped exploit prevention).

Proof: If E1 is true, all six conjuncts are true, implying L and m. If L and m are true, q is true by definition of L, so both E0 and E1 are true. If L is false, a conjunct of E1 is false and E1 is false regardless of E0. These cases cover every assignment and each of the three path labels because the modeled guard is identical on every path. For nonvacuity, choose q=m=1, a=0, r=t=o=1 to exhibit a baseline forbidden effect blocked by E1. Choose all six bits equal to 1 for benign preservation. QED within D.

## Independent evidence

The generator exports a complete finite certificate. The independently implemented verifier enumerates expected domain tuples and checks each explicit result, exact domain membership, model/spec hashes, nonvacuity, and rejects seven intentionally corrupted certificates. Run:

    python3 model.py
    python3 verify.py

No external dependency is needed. The logical argument is independent of execution. The checker is not itself formally verified. Hash binding detects substitutions relative to the local model/spec; it does not authenticate a supplier or establish deployment-time identity. The finite domain is exact for the defined abstraction, not a proof for arbitrary software, concurrency, liveness, protocol state, real reachability or an actual vendor. No populated workbook proof status results from this example. The sample illustrates obligations P02, P03, P07-P09, P14 and P19 only at the abstract level.
