# Build transcript — One Packet, One Genius Upgrade

Date: 2026-12-20 (Asia/Jakarta)
Bounty: https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040

## Task

Check other free make.fun bounties, identify the wallet blocker, and prepare an entry. The user confirmed the choice was open and that they would handle the wallet themselves later.

## Research notes

- Account on make.fun was already signed in as @arie-juandhi.
- Free alternatives noted: Boost X ($100, needs a public X account), Make the best flight game ($100), Rego JS ($250), Sharpe-ratio trading strategy ($250), and several $2 one-line minis.
- Chosen bounty: "One Packet, One Genius Upgrade" — free to enter, $2 prize pool, round 1 closes Mon Dec 21, 7:01 AM, final closes Wed Dec 23, 7:01 AM (site display times).
- Brief requirements: one English sentence, 1-180 characters, about the single best upgrade for a packet of instant noodles; the program must write the text to /output/entry.txt; judged on deliciousness, practicality, and vividness.
- The live entry feed was dominated by chili crisp, egg yolk, garlic oil, and miso butter, so a technique-based upgrade was chosen to stand apart while staying cheap and practical.

## Wallet blocker

The "Link a wallet" dialog reported that no Solana wallet was found in this browser. Rewards are paid to the linked wallet, and the entry submission is signed by that wallet, so submission must wait until the user installs/links a Solana wallet (for example Phantom) themselves.

## Entry sentence (157 characters)

Crisp the drained noodles in a hot pan with their seasoning until lacy and golden, then splash back a little broth so crisp edges meet silky, savory strands.

## Implementation

- Created public repository ariejuandhi-bit/one-packet-one-genius-upgrade with README and MIT LICENSE.
- Added main.py at the repository root: it creates /output if needed and writes the entry sentence to /output/entry.txt using only the Python standard library.
- Verified the sentence is a single English sentence within the 180-character limit.

## Remaining steps for the user

1. Install/link a Solana wallet on make.fun.
2. Open "Submit an entry" on the bounty page, paste the repository commit link, upload this transcript, and sign/submit with the wallet before the round deadline.
