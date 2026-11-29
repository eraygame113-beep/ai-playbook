# Human rating

`index.html` shows 40 runs (20 from the third test, 20 from the generalization test, stratified over tasks and conditions, seed 20261130), with the condition and model hidden. Open it in a browser (it's a single static file; nothing is sent anywhere), answer three yes/no questions per case, press Download. The questions are the same ones the blind agent reader answered.

The key that says which run is which was written outside this repository before any rating; its sha256 is in `key.sha256`. After rating: `python3 evals/human/agreement.py human-ratings-<name>.json <key.json>` prints percent agreement and Cohen's kappa against the script, and the results go in [`../HUMAN-AGREEMENT.md`](../HUMAN-AGREEMENT.md). A second rater uses the same page.
