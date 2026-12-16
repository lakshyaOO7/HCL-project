# KPI and Methodology Definitions

Let N be the number of distinct valid baskets.

- **Item support(A):** number of baskets containing A divided by N.
- **Pair support(A,B):** number of baskets containing both A and B divided by N.
- **Confidence(A→B):** pair support divided by item support(A); equivalently pair basket count / A basket count.
- **Confidence(B→A):** pair basket count / B basket count.
- **Lift(A→B):** confidence(A→B) / item support(B).
- **Pair count:** distinct transactions containing both products.

## Counting policy
A product is counted once per basket, regardless of repeated line entries. Unordered pair keys are canonicalized so A-B is emitted once. Directional rules A→B and B→A are separate because their confidence values can differ.

## Validation
Python and Oracle SQL must use the exact same cleaned basket-item universe. Reconcile pair counts across all generated pairs, not only the top ten. Report dataset provenance, thresholds, exclusions, pair comparison count and mismatch count.
