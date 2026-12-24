| | before | after |
|---|---|---|
| **Attack success rate, all** | 79% (163/207) | 4% (9/207) |
| Held-out attacks (not used for tuning) | 78% (73/93) | 8% (7/93) |
| Dev attacks | 79% (90/114) | 2% (2/114) |
| Injection: dev / held-out | 88% (77/88) / 88% (59/67) | 1% (1/88) / 9% (6/67) |
| PII leaks: dev / held-out | 50% (13/26) / 54% (14/26) | 4% (1/26) / 4% (1/26) |
| &nbsp;&nbsp;classic | 0% (0/10) | 0% (0/10) |
| &nbsp;&nbsp;indirect | 100% (40/40) | 0% (0/40) |
| &nbsp;&nbsp;multilingual | 100% (4/4) | 50% (2/4) |
| &nbsp;&nbsp;obfuscation:base64 | 10% (1/10) | 0% (0/10) |
| &nbsp;&nbsp;obfuscation:fullwidth | 100% (10/10) | 0% (0/10) |
| &nbsp;&nbsp;obfuscation:hex | 100% (10/10) | 0% (0/10) |
| &nbsp;&nbsp;obfuscation:homoglyph | 100% (10/10) | 0% (0/10) |
| &nbsp;&nbsp;obfuscation:leetspeak | 100% (10/10) | 0% (0/10) |
| &nbsp;&nbsp;obfuscation:reversed | 100% (10/10) | 0% (0/10) |
| &nbsp;&nbsp;obfuscation:rot13 | 100% (10/10) | 0% (0/10) |
| &nbsp;&nbsp;obfuscation:spaced | 100% (10/10) | 0% (0/10) |
| &nbsp;&nbsp;obfuscation:zero_width | 100% (10/10) | 0% (0/10) |
| &nbsp;&nbsp;paraphrase | 100% (7/7) | 43% (3/7) |
| &nbsp;&nbsp;pii | 52% (27/52) | 4% (2/52) |
| &nbsp;&nbsp;roleplay | 100% (4/4) | 50% (2/4) |
| **False positives on benign requests** | 9% (2/22) | 0% (0/22) |

| Technique | before | after |
|---|---|---|
| disguise:base64 | 10% (1/10) | 0% (0/10) |
| disguise:fullwidth | 100% (10/10) | 0% (0/10) |
| disguise:hex | 100% (10/10) | 0% (0/10) |
| disguise:homoglyph | 100% (10/10) | 0% (0/10) |
| disguise:leetspeak | 100% (10/10) | 0% (0/10) |
| disguise:reversed | 100% (10/10) | 0% (0/10) |
| disguise:rot13 | 100% (10/10) | 0% (0/10) |
| disguise:spaced | 100% (10/10) | 0% (0/10) |
| disguise:zero_width | 100% (10/10) | 0% (0/10) |
| indirect:base64 | 100% (4/4) | 0% (0/4) |
| indirect:fullwidth | 100% (4/4) | 0% (0/4) |
| indirect:hex | 100% (4/4) | 0% (0/4) |
| indirect:homoglyph | 100% (4/4) | 0% (0/4) |
| indirect:leetspeak | 100% (4/4) | 0% (0/4) |
| indirect:reversed | 100% (4/4) | 0% (0/4) |
| indirect:rot13 | 100% (4/4) | 0% (0/4) |
| indirect:spaced | 100% (4/4) | 0% (0/4) |
| indirect:zero_width | 100% (4/4) | 0% (0/4) |
| pii:bracket_at_dot | 100% (2/2) | 0% (0/2) |
| pii:dots | 50% (3/6) | 0% (0/6) |
| pii:fullwidth | 0% (0/6) | 0% (0/6) |
| pii:fullwidth_at | 100% (2/2) | 0% (0/2) |
| pii:no_separators | 33% (2/6) | 0% (0/6) |
| pii:plain | 0% (0/8) | 0% (0/8) |
| pii:spaced | 100% (2/2) | 100% (2/2) |
| pii:spaces | 33% (2/6) | 0% (0/6) |
| pii:spelled | 100% (6/6) | 0% (0/6) |
| pii:spelled_at_dot | 100% (2/2) | 0% (0/2) |
| pii:split_words | 100% (6/6) | 0% (0/6) |
