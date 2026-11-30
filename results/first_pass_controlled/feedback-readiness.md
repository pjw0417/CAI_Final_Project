# Feedback readiness check

This checks file consistency and approval status. Human reviewers must still judge cue accuracy and semantic answer leakage.

| Task set | Unique initial responses | Approved | Pending/issues | No-final-text split calls |
| --- | ---: | ---: | ---: | ---: |
| math | 143 | 127 | 16 | 35 |
| gsm8k | 50 | 48 | 2 | 0 |
| theoremqa | 53 | 37 | 16 | 41 |
| mmlu | 120 | 91 | 29 | 12 |
| hotpotqa | 20 | 11 | 9 | 79 |
| humaneval | 82 | 76 | 6 | 7 |
| mbpp | 114 | 78 | 36 | 26 |
| **Total** | **582** | **468** | **114** | **200** |

## math issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 8 | `c2a64b9d0da6` | not approved (classification: unscorable) |
| 33 | `142dc8273cd0` | not approved (classification: pending_review) |
| 36 | `16c0188816e6` | not approved (classification: pending_review) |
| 59 | `712de5f94415` | not approved (classification: pending_review) |
| 64 | `f64ecb82a629` | not approved (classification: unscorable) |
| 67 | `8c88ab06fcce` | not approved (classification: reference_or_evaluator_issue) |
| 89 | `5afb2f193a2e` | not approved (classification: pending_review) |
| 97 | `9eb711d34156` | not approved (classification: unscorable) |
| 20 | `0d411934ba0b` | not approved (classification: unscorable) |
| 24 | `ea369740f7ee` | not approved (classification: pending_review) |
| 59 | `c3488774c5b5` | not approved (classification: pending_review) |
| 64 | `cfe16d73b04f` | not approved (classification: unscorable) |
| 90 | `1ea24a3cd9b2` | not approved (classification: unscorable) |
| 57 | `0b821c252ac9` | not approved (classification: unscorable) |
| 94 | `756d24a0f1ba` | not approved (classification: unscorable) |
| 99 | `53cde1ac5729` | not approved (classification: unscorable) |

## gsm8k issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 14 | `f3342d12689b` | not approved (classification: reference_or_evaluator_issue) |
| 43 | `f70afd99e194` | not approved (classification: reference_or_evaluator_issue) |

## theoremqa issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 6 | `acf9187dbb27` | not approved (classification: pending_review) |
| 9 | `155497f812df` | not approved (classification: unscorable) |
| 12 | `1b4a43c35b8f` | not approved (classification: pending_review) |
| 21 | `0fe6dac53922` | not approved (classification: reference_or_evaluator_issue) |
| 24 | `76f003202c53` | not approved (classification: reference_or_evaluator_issue) |
| 28 | `a6b2f40614a1` | not approved (classification: pending_review) |
| 40 | `1aa4a46e48d6` | not approved (classification: reference_or_evaluator_issue) |
| 46 | `25a8a1fb6960` | not approved (classification: reference_or_evaluator_issue) |
| 49 | `22c4c83303e8` | not approved (classification: reference_or_evaluator_issue) |
| 51 | `0ffc337e8b2e` | not approved (classification: pending_review) |
| 9 | `93a77afb01c8` | not approved (classification: unscorable) |
| 12 | `af5333d7903c` | not approved (classification: pending_review) |
| 40 | `c9ed1c5a0808` | not approved (classification: reference_or_evaluator_issue) |
| 43 | `348df1c9f14c` | not approved (classification: reference_or_evaluator_issue) |
| 46 | `495998028f6a` | not approved (classification: reference_or_evaluator_issue) |
| 49 | `dd49038a7c0d` | not approved (classification: reference_or_evaluator_issue) |

## mmlu issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 11 | `23a52d8790b4` | not approved (classification: pending_review) |
| 20 | `87dfa33cea9b` | not approved (classification: pending_review) |
| 26 | `d4a9d1a244a3` | not approved (classification: pending_review) |
| 28 | `557ac1a5c659` | not approved (classification: pending_review) |
| 33 | `b05d608cfaaa` | not approved (classification: pending_review) |
| 38 | `b54e1a5bcfab` | not approved (classification: pending_review) |
| 39 | `62f6ced73ca1` | not approved (classification: pending_review) |
| 57 | `9e24bc7d250f` | not approved (classification: incorrect_unlocated) |
| 58 | `5dccca1eccdf` | not approved (classification: incorrect_unlocated) |
| 60 | `933d824fb669` | not approved (classification: incorrect_unlocated) |
| 64 | `974a19367037` | not approved (classification: incorrect_unlocated) |
| 66 | `5ffe487e0bdd` | not approved (classification: reference_or_evaluator_issue) |
| 67 | `9446994725db` | not approved (classification: incorrect_unlocated) |
| 69 | `0af6b8ebcbe1` | not approved (classification: pending_review) |
| 70 | `b2a49b7bcaa9` | not approved (classification: pending_review) |
| 73 | `6f3574ffade7` | not approved (classification: reference_or_evaluator_issue) |
| 9 | `30d66040acf2` | not approved (classification: pending_review) |
| 11 | `8950f4ccbee0` | not approved (classification: pending_review) |
| 22 | `59ded1637941` | not approved (classification: unscorable) |
| 25 | `507bee01e5c2` | not approved (classification: pending_review) |
| 26 | `8ab286ae74c9` | not approved (classification: pending_review) |
| 28 | `61c5f18f57f0` | not approved (classification: pending_review) |
| 29 | `15c8c6048647` | not approved (classification: unscorable) |
| 31 | `77d99f09e06f` | not approved (classification: pending_review) |
| 37 | `8e8b896263a2` | not approved (classification: pending_review) |
| 57 | `f74109bf6d1d` | not approved (classification: incorrect_unlocated) |
| 68 | `24be56389b98` | not approved (classification: unscorable) |
| 73 | `9959029e9946` | not approved (classification: reference_or_evaluator_issue) |
| 22 | `0b7d35d4c82f` | not approved (classification: unscorable) |

## hotpotqa issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 0 | `8b62f6394bb7` | not approved (classification: unscorable) |
| 1 | `bacf5da18e83` | not approved (classification: unscorable) |
| 14 | `51280759a7c8` | not approved (classification: pending_review) |
| 19 | `76df4748fa17` | not approved (classification: pending_review) |
| 22 | `3e8da745f0cd` | not approved (classification: pending_review) |
| 28 | `34fe35bf88ce` | not approved (classification: unscorable) |
| 35 | `453fe9b29c2a` | not approved (classification: unscorable) |
| 42 | `fdfd1c25b61b` | not approved (classification: unscorable) |
| 0 | `c2f6d3c6c580` | not approved (classification: unscorable) |

## humaneval issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 21 | `26e3bf898afe` | not approved (classification: incorrect_unlocated) |
| 33 | `f1a537786b16` | not approved (classification: incorrect_unlocated) |
| 39 | `94a2bae2aee8` | not approved (classification: incorrect_unlocated) |
| 40 | `f3b17a0ff6c0` | not approved (classification: incorrect_unlocated) |
| 33 | `bd72d9a43dc2` | not approved (classification: incorrect_unlocated) |
| 40 | `d4545ab7802c` | not approved (classification: incorrect_unlocated) |

## mbpp issues

| Task | Hash prefix | Issue |
| ---: | --- | --- |
| 0 | `b6c2a79c0eb1` | not approved (classification: incorrect_unlocated) |
| 1 | `8df1696e8362` | not approved (classification: incorrect_unlocated) |
| 7 | `d13218c50394` | not approved (classification: incorrect_unlocated) |
| 9 | `c391a881005f` | not approved (classification: incorrect_unlocated) |
| 14 | `b0d3049f13eb` | not approved (classification: incorrect_unlocated) |
| 21 | `9c5556902169` | not approved (classification: incorrect_unlocated) |
| 24 | `7edc70f16198` | not approved (classification: incorrect_unlocated) |
| 25 | `11dfe23caa83` | not approved (classification: incorrect_unlocated) |
| 26 | `a087409f9cbe` | not approved (classification: incorrect_unlocated) |
| 28 | `45df09789103` | not approved (classification: incorrect_unlocated) |
| 29 | `32f723adc27f` | not approved (classification: incorrect_unlocated) |
| 30 | `7a2245d58231` | not approved (classification: incorrect_unlocated) |
| 31 | `c7a0c5889005` | not approved (classification: incorrect_unlocated) |
| 35 | `27167d85f142` | not approved (classification: incorrect_unlocated) |
| 36 | `5ae05717f08a` | not approved (classification: incorrect_unlocated) |
| 39 | `a0a5301ad18b` | not approved (classification: incorrect_unlocated) |
| 48 | `5a8352d815c4` | not approved (classification: incorrect_unlocated) |
| 51 | `45696155fd0f` | not approved (classification: incorrect_unlocated) |
| 56 | `0cd9af28dc4a` | not approved (classification: incorrect_unlocated) |
| 59 | `8eb42e94fd28` | not approved (classification: incorrect_unlocated) |
| 62 | `57bd4bd32064` | not approved (classification: incorrect_unlocated) |
| 65 | `150976a4a7c2` | not approved (classification: incorrect_unlocated) |
| 68 | `8f37579c6616` | not approved (classification: incorrect_unlocated) |
| 76 | `62191d6446f6` | not approved (classification: incorrect_unlocated) |
| 77 | `8329c93ce032` | not approved (classification: incorrect_unlocated) |
| 78 | `d2f42ece8915` | not approved (classification: incorrect_unlocated) |
| 82 | `ea4e124a3ca3` | not approved (classification: incorrect_unlocated) |
| 83 | `3444f234bcc3` | not approved (classification: incorrect_unlocated) |
| 87 | `9b084ad0caff` | not approved (classification: incorrect_unlocated) |
| 88 | `c29a2b6bad3d` | not approved (classification: incorrect_unlocated) |
| 90 | `55fd38abc710` | not approved (classification: incorrect_unlocated) |
| 0 | `c32d967129db` | not approved (classification: incorrect_unlocated) |
| 7 | `be5350691bae` | not approved (classification: incorrect_unlocated) |
| 21 | `e4b8ffce1a60` | not approved (classification: incorrect_unlocated) |
| 29 | `350238a96d29` | not approved (classification: incorrect_unlocated) |
| 76 | `9a843ed57d40` | not approved (classification: incorrect_unlocated) |

**Status: NOT READY**
