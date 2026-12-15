# Confusion matrices: judge and Levenshtein vs human labels

Positive = meaning kept. n = 10 loops from results/human.csv. cosine_sim is null on this machine, so levenshtein_sim >= 0.6 replaces it.

## Rows

| id | text | noise | level | human | judge | levenshtein_sim | lev >= 0.6 |
|---|---|---|---|---|---|---|---|
| h01 | t1.txt | char | 0.2 | yes | yes | 0.8451 | yes |
| h02 | t3.txt | none | 0.0 | yes | yes | 0.4794 | no |
| h03 | t2.txt | char | 0.4 | no | no | 0.4934 | no |
| h04 | t4.txt | char | 0.2 | no | no | 0.6499 | yes |
| h05 | t3.txt | char | 0.2 | yes | yes | 0.5935 | no |
| h06 | t3.txt | word | 0.2 | no | no | 0.2172 | no |
| h07 | t2.txt | word | 0.4 | no | no | 0.1431 | no |
| h08 | t4.txt | none | 0.0 | no | yes | 0.1933 | no |
| h09 | t4.txt | char | 0.4 | no | no | 0.6684 | yes |
| h10 | t4.txt | word | 0.4 | no | no | 0.2181 | no |

## Metrics

| method | TP | FP | FN | TN | accuracy | precision | recall |
|---|---|---|---|---|---|---|---|
| judge meaning_preserved | 3 | 1 | 0 | 6 | 0.90 | 0.75 | 1.00 |
| levenshtein_sim >= 0.6 | 1 | 2 | 2 | 5 | 0.60 | 0.33 | 0.33 |

precision = TP / (TP + FP); recall = TP / (TP + FN); n/a = no positive predictions.
