# UEM-Omega v0.1
Finite non-sentient hidden-integer model. The local environment returns parity of hidden & mask. The global candidate set is filtered by observations. The mirror chooses a mask minimizing partition imbalance, not an arbitrary synthesized program. Removed-state lists permit reconstruction of prior candidate sets by reverse union. The verifier independently checks witnesses and partitions, but shares the module and is not an external audit.

For a uniform prior over 8 states, observations (1,0),(2,0),(4,0) reduce candidate counts 8,4,2,1: 3 bits total log2 cardinality reduction. Repeating (1,0) adds zero bits; (0,0) adds zero; contradictory observations produce INCONSISTENT, not infinite knowledge. Information originates in the hidden state oracle, not computation alone. A deterministic simulation of already known inputs cannot supply independent evidence about an unknown external state.

Run python3 research/uem/model.py. Local execution: PASS: 527 adaptive cases, 527 tamper cases, 3 counterexamples.

Conceptual mapping: UGTM finite computation; USSC witness search; GM adaptive query revision; ULGSC cross-layer observation; USCC finite candidate exhaustion; UHFPC stopping at singleton; FUHPC fictional motivation only. These are analogies, not full integration with historical executables or proofs of the conjectures. No biological subjects, private experiences, resurrection or extraterrestrial claims. No deployment or workflow changes. Independent human review pending.
