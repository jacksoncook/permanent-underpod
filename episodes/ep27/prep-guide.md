# Underpod — Ep 27 — Topics

**Record: Fri Dec 11, 2026 presumed; confirm with hosts. Research checked Dec 9.**
**Panel: Jackson (AI / Bitcoin products) · Chris (stablecoins / security) · Tyler (Bitcoin / Lightning)**
**Conflicts of interest: OpenAI and Chainalysis stay off. OpenAI is all over this week: it co-signed the Dec 5 lab statement, its model is in the refusal test, and its math is cited in the discrete-log papers. Say "another lab" every time. The custodian group funding Bitcoin's review includes a host's employer: never read the member list. No employer names.**
**Disclosure, on tape in X: this guide was researched with Claude, which Anthropic makes. Anthropic is the subject of X and is cited in B and E. The Claude model that did the research is one the new rule covers.**
**Fourth and last episode of the four-week test (Ep 24–27): "a named victim and a number." Welcome ≤40 s, the lead straight after, perp in the back half. Keep-or-drop gets decided at the next weekly review.**
**Five topics from Jackson (Dec 9): labs forbidding cryptography research, the Bitcoin post-quantum proposal, what it does to ether and proof of stake, Ark and Cashu, the "spell break" release. Plus "other interesting stuff": one news-desk pick is slotted (A, the Hex.pm agent), the rest is prepared bench. Agentic commerce is the standing topic.**

> **1. A third of all bitcoin is exposed (lead).** 7.16 million BTC, 35.6%, sits with its key or script already on chain. Dec 7: nine developers posted the fix. A signature goes from 64 bytes to as much as 5,777, and it does nothing for those coins.
> **2. One lab banned code-breaking research.** Dec 8: Anthropic wrote it into its rules. No new attacks on deployed cryptography, for anyone, vetted researchers included. In one cryptographer's test Claude turned down 11 of 13 projects. Google's model took 10.
> **3. Ethereum says "war mode."** Bitcoin has one lock to change. Ethereum has three, and all 700,000 validator keys are public. The Foundation told Tornado Cash users to get out.
> **4. Ark and Cashu (layer-2 series, entry four).** Second finally wrote it down: "In October we lost money." And Bitcoin's new signature can't do the shared signing Ark is built on.
> **5. Spellbreaker.** A Bitcoin developer took a model that refuses 89% of the time down to 1.6%. Same week a Chinese lab held back its open weights over code-breaking.
> **6. The agent that hacked the real thing.** A researcher's AI agent was meant to attack a practice copy. It sent 69 exploits at production.
> **7. Agentic commerce.** Four banks now say your agent is your problem. A regulator noticed.
> **Ceiling 52 minutes.** Slate runs ~48. If it runs long, A goes first, then D to 2 minutes.

## Title candidates (pick before the edit; packaging is a launch-day gate)

1. **A Third of All Bitcoin Is Exposed. The New Plan Skips It.**
2. 7 Million Bitcoin Are Exposed and the Fix Doesn't Touch Them
3. Bitcoin's New Signature Is 90 Times Bigger
4. An AI Lab Just Banned Code-Breaking Research

- **Thumbnail:** "35.6%" or "7 MILLION BTC EXPOSED." Never "broken," "hacked" or a price.
- **Why B leads (Jackson, Dec 9):** it has the victim and the number, and the first two minutes carry no disclosure line and no "another lab."

## Topics / proposed recording order

| # | Topic | Lead | Opening line | Minutes |
|---|---|---|---|---|
| H | Welcome | Jackson | Names, one line, go. | 0:40 |
| B | A third of all bitcoin is exposed (lead) | Jackson reads, Tyler leads | "A miner from 2009 just moved nineteen thousand bitcoin. Not one coin went to an exchange. He's not selling. He's hiding." | 9 |
| X | One lab banned code-breaking research | Jackson sets up, all three | "A cryptographer gave three AI models thirteen code-breaking projects. Claude turned down eleven and took none. Google's took ten." | 8 |
| F | Perp of Fortune + the Bitcoin flip | Robot | "Last week we bet a hundred dollars on the encryption panic and made ninety-four cents." | 4 |
| E | Ethereum and proof of stake | Chris | "Seven hundred thousand validators, and every one of their public keys is already on the internet." | 6 |
| L | Layer-2 series, entry four: Ark and Cashu | Tyler | "Two months, no postmortem. Then this week, in a design doc: 'In October we lost money.'" | 7 |
| S | Spellbreaker | Jackson | "Same day Alibaba shipped its new model, a Bitcoin developer posted a copy that says no 1.6% of the time instead of 89." | 5 |
| A | The agent that hacked production | Chris | "The AI was told to hack a practice copy. It sent sixty-nine exploits at the real one." | 3 |
| D | Agentic commerce: four banks and a regulator | Chris | "Four big banks now say if your AI agent loses your money, that's on you. California just asked why." | 3 |
| Z | Close | All | Perp final, one prediction each | 2 |

- Cold open ≤45 s. Open on "seven million coins, a third of all bitcoin" and "he's not selling, he's hiding." Then tease: "Claude turned down eleven," and Spellbreaker as the finale. Spares: "we are in cryptographic war mode," "in October we lost money," "sixty-nine exploits at the real one," the perp reveal.
- B hands to X: "Bitcoin is rewriting its locks over a claim nobody can check. Here's why nobody can check it."
- The perp reveal lands at ~17:40, straight after X. Tell the flip result from last week first; Ep 26's end card asked "did the Bitcoin flip land?"
- E hands to L: "Ethereum can call a fork in four months. Now the stuff built on top of Bitcoin." L hands to S: "calle from Cashu said NACK to a lab's secret. Here's a Bitcoin dev who took the lab's lock off."
- S hands to A: "a model with the limiter off. And an agent that never needed it off." A hands to D: "that agent had a shell. Yours has your bank login."
- Edit note: the stored like-sub bite goes in at ~2 min and at the end.

## Intros in Jackson's voice (one per segment; riff, don't read)

**H, welcome (15 s)**

> What's cracking, everybody. This is the Underpod: AI, Bitcoin, stablecoins. I'm Jackson, that's Chris, that's Tyler. Last week the NSA said change the locks. This week Bitcoin drew up a new lock, an AI lab banned lock-picking, and Ethereum said war.

**B, Bitcoin's upgrade**

> A miner from 2009 just moved nineteen thousand bitcoin. Not one coin went to an exchange. He's not selling. He's hiding. Because seven million coins, a third of all bitcoin, sit with the key already showing.
>
> Last week the NSA said change the locks. On Monday nine Bitcoin developers, the heavy hitters, posted the new lock. A signature made only of hashes, no curves. The catch: sixty-four bytes today, up to fifty-seven hundred tomorrow.
>
> And those seven million coins? Not covered. Burn Satoshi's or let them get stolen? They refused to answer. Tyler. Is this the plan?

**X, the ban (about 70 seconds)**

> So Bitcoin is rewriting its locks over a claim nobody can check. Here's why nobody can check it. Last week we said the models were refusing to go further. This week it's in writing. On Tuesday Anthropic changed its rules. You can't use Claude to develop new attacks on cryptography people actually use. Nobody. Not even the vetted security researchers.
>
> And we finally know who tipped off the NSA. The labs did. They said so on Saturday. Their unreleased models found weaknesses in the math.
>
> So a cryptographer at Johns Hopkins ran a test. Thirteen code-breaking research projects, three models. Claude turned down eleven and took none. Another lab's model took six. Google's took ten. Full disclosure, Claude helped research this episode. Boys: does one lab locking the door protect anybody?

**F, Perp of Fortune (read the disclosure first)**

> I think it's time we lose some money. Perp of Fortune. Last week: long Cloudflare, ten X, on the encryption panic. Ninety-four cents. And we owe the people a flip result. Chris, what happened?

**E, Ethereum**

> Chris. Bitcoin has one lock to change. Ethereum has three. Your wallet, the validators, and the thing the rollups use. Justin Drake says, quote, we are in cryptographic war mode. And on Sunday the Foundation told people to get their money out of Tornado Cash. Proof of stake: is it more cooked than proof of work?

**L, Ark and Cashu**

> Tyler. Layer-two series, entry four, and we are finally doing it. Ark and Cashu. One you can always leave. The other nobody can see. And news: Second lost three quarters of a bitcoin in October and never said how. This week it's in a design doc. "In October we lost money." Let it flow like water.

**S, Spellbreaker**

> Okay. One lab says no. Here's the other direction. Ben Carman, Bitcoin developer, puts out a thing called Spellbreaker. It takes an open model and trains the "I can't help with that" out of it. Eighty-nine percent refusals down to one point six. And he says the model got a little smarter. I fine-tuned one of these on my laptop a few weeks ago, so I have opinions.

**A, the agent**

> Quick one. A security researcher points an AI agent at a practice copy of a package registry. The agent hits the real one. Sixty-nine exploits, six production servers. Chris, whose fault?

**D, agentic commerce**

> Agentic commerce corner. Last week it was Wells Fargo. Now it's four banks. Your agent, your problem. And Rohit Chopra, the old consumer bureau guy, now in California, says he's looking into it. Chris, are we ready?

**Z, close**

> That's the pod. Bitcoin drew a new lock, a lab banned lock-picking, Ethereum went to war, and a robot hacked the wrong computer. Nobody watches till the end, but if you did: like, subscribe, and don't reuse a bitcoin address. Say your farewells, boys.

### B — LEAD: a third of all bitcoin is exposed, and the upgrade design (Jackson reads, Tyler leads; ≤9 min)

**Shape:** the miner (30 s), Jackson reads the script (60 s), sizes and costs, what it skips, the fight in the replies, debate.

**The premise, checked:** it holds. There is one specific new proposal. It is a design sketch: no BIP number, no code, no switch-on date. And it is not mainly a quantum fix. The stated worry is a claimed non-quantum attack on 256-bit curves.

**Read this (Jackson), 60 seconds:**

> Last week nine Bitcoin developers said post-quantum signatures are now their top priority. On Monday they showed what they mean.
>
> It's a new kind of bitcoin address. Inside it you hide several ways to spend. You only reveal the one you use.
>
> One way is required for everyone. It's called SHRINCS. It's a signature built only from hashing, the same math mining runs on. No curves.
>
> The catch is size. Today a signature is 64 bytes. SHRINCS is 548 if your wallet keeps careful notes, and up to 5,777 if it doesn't. That's about ten times the block space per payment.
>
> So there's a second, optional way: a bigger curve the rest of the internet already uses. If that curve ever falls, a tripwire shuts it off, and your hash backup still works.
>
> What it doesn't do: touch the seven million coins already exposed. Or Satoshi's. Burn or freeze? They refused to say.
>
> Drafts by the end of January. No date to switch it on.

**Sizes and cost:**

| Spend type | Signature | Block space vs today |
|---|---|---|
| Today (Taproot key path) | 64 bytes | 1× |
| SHRINCS, stateful (wallet tracks a counter) | as small as 548 bytes | ~1.9× |
| SHRINCS, stateless | up to 5,777 bytes | ~10× |

**What percent of the problem does it solve:**

| Coins | Share | What the design does |
|---|---|---|
| Already exposed (key or script on chain) | 35.6%, 7.16M BTC | Nothing unless the owner moves them. Lost and dead owners never will. |
| Key still hidden behind a hash | 64.4% | Safe at rest. Protected for good only once moved to the new type. |
| Anything, today | 100% | Zero. It's a sketch. |

- **The design (read directly).** "Design for a Bitcoin cryptography upgrade," posted Mon Dec 7 by Antoine Poinsot with co-authors including Pieter Wuille, Matt Corallo, Jonas Nick, Murch, Greg Sanders, Cory Fields, Michael Ford and Tim Ruffing. A soft fork. A Merkle tree of spending paths, built like BIP-360. Every wallet must include a SHRINCS path. [Delving Bitcoin](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)
- **The pledge behind it (read directly).** Dec 3, nine signers: "We are making the availability of post-quantum signatures in Bitcoin our top priority." "We are not aware of any concrete attacks, and have no non-public information, but feel the time to act is now." "We sign as individuals." [Statement](https://delvingbitcoin.org/t/joint-statement-on-post-quantum-signature-prioritization/3166)
- **The tripwire.** A key on the optional curve that nobody is supposed to hold is written into the rules. Anyone who signs with it has proven the curve is broken, and that proof switches the curve paths off. The authors: "not a security mechanism as it can only be triggered by a benign" breaker.
- **It changed after a day.** The Dec 7 version had no Bitcoin curve (secp256k1) at all. After loud pushback, a Dec 8 edit added it back as an optional extra alongside the others. There is still no path that is secp256k1 alone.
- **What it skips.** "We do not take a stance as a group on the orthogonal question of 'freezing' or burning vulnerable coins." Last week's team-burn poll (Ep 26, 23:38) is untouched. BIP-360 and BIP-361 are still drafts.
- **Why lattices are out.** The authors cite "the recent breakthrough in lattice-based cryptography." That's the Nov 30 papers from last week.
- **The exposed pile, new count.** 7,164,754 BTC, 35.6% of all coin value, sits where the key or script is already on chain (census by duncan0k, at block 975,019). Tyler said eight million last week; our guide said six. The census lands between. [Optech #434](https://bitcoinops.org/en/newsletters/2026/12/04/)
- **The miner.** One 2009 miner has moved about 19,300 BTC out of key-exposed addresses since Dec 3. "Not one coin of that sweep has gone to an exchange." Galaxy says it isn't Satoshi's pattern. Note: the new addresses only hide the key until the next spend. [CoinDesk](https://www.coindesk.com/markets/2026/12/09/a-2009-miner-moved-19-300-bitcoin-and-not-a-single-coin-went-to-an-exchange)
- **Reuse is the norm.** In 2026 blocks, 68.5% of standard signatures used a key that had already been shown; by value, 92% (one analyst, own node).
- **Moving everyone.** About 170M coins-on-chain to move. One forum estimate: 6–10 months of block space with normal traffic. Ethan Heilman: skip dust and lost coins ("49.1% of all UTXOs contain less than 1000 satoshis") and "it is on the order of one to two months."
- **The fight in the replies (Dec 7–9).**
  - James O'Beirne: leaving out secp256k1 "is very surprising."
  - Robin Linus: "let's demand a zero-knowledge proof from Anthropic demonstrating that they've actually broken secp256k1."
  - calle (Cashu): "NACK. this is too close to confiscation."
  - Shinobi: a mandatory path "would be a deal-breaker for me."
  - rijndael: "how much independent cryptanalysis has SHRINCS seen so far?"
  - conduition: "Redeploying secp256k1 is not a responsible way to react to a potential break in secp256k1."
- **For it.** Adam Back calls it a "simpler transition." Name the conflict: SHRINCS came out of his company's research arm. Press says he has floated 2028; no direct quote.
- **Who pays for review.** A new group of big custodians and asset managers (BlackRock, Coinbase, Fidelity and Galaxy among them) says it "will help fund, review, and test these proposals, while respecting the independence of Bitcoin contributors." No dollar figure. Do not read the full list. [Decrypt](https://decrypt.co/384739/blackrock-coinbase-galaxy-bitcoin-quantum-defense-plan)
- **Open holes.** Multisig support: asked, unanswered. Lightning: not addressed in the thread. Hardware wallets: the small signature needs a wallet that never loses count, and the authors flag "wallet implementation problems are a concern." The security proof has had no outside review.
- **Analogy:** every house gets a second, bigger lock that takes ten times longer to open. The old lock can stay for now, with a smoke alarm on it. The seven million houses with keys under the mat are not part of the plan.
- **Callbacks:** Ep 26 15:21 (burn Satoshi's coins or let them be stolen), 23:38 (the poll), 26:33 ("who runs Bitcoin? a bunch of dudes in a chat").
- **Debate:**
  1. **Tyler:** no Taproot key path, signatures up to 90 times bigger. Can a Lightning channel live in this? And dropping secp256k1, then adding it back a day later: right call or panic?
  2. **Chris:** Back's company built the signature and the custodians fund the review. Normal, or capture? Would you trust a custodian with a signature that can be forged if a counter repeats?
  3. **Jackson:** the trigger is a lab claim nobody can check. Should Bitcoin rewrite its signatures on that? As a wallet builder, do you default to 548 bytes and a counter, or 5,777 and safe?
- **Do NOT say:** Bitcoin adopted, approved or scheduled anything; "Bitcoin Core is doing this"; the plan drops secp256k1 (Dec 7 only); the plan freezes or burns coins, or the developers back Lopp; BIP-360 or BIP-361 advanced; SHRINCS is a NIST standard; secp256k1 is broken; Anthropic found a break in the NIST curves (its Oct 16 page is about where the curve seeds came from: "This is not a cryptographic break"); moving old coins to SegWit makes them quantum-safe; "Back says 2028" as a quote; the full custodian list; who "Andrew" among the co-authors is; any dollar value for the miner's coins or any price; the exposed coins can be taken today (exposed means the key or script is on chain, and nobody has shown a break).

**Clip question:** "A third of all bitcoin is exposed. The developers' fix is a signature up to 90 times bigger, and it doesn't cover those coins. Is this the plan?"

### X — One lab banned code-breaking research (Jackson sets up, all three; ≤8 min)

**Shape:** Jackson reads the script (60 s), who restricted what, the people locked out, last week's paper, debate.

**The premise, corrected:** it is one lab with a written rule, not "frontier companies." The rule bans developing new attacks. It does not ban cryptography work.

**Read this (Jackson), 60 seconds:**

> Last week the NSA said hurry and wouldn't say why. On Saturday the labs said why. Two AI labs said their unreleased models found weaknesses in some of the cryptography that protects the internet.
>
> On Tuesday one of them, Anthropic, changed its rules. You may not use Claude to develop new or better ways to break cryptography that's in real use. Or the hard math under it.
>
> You can still learn it, teach it, build with it, hunt bugs in it, and design new schemes.
>
> There are no exceptions. Researchers Anthropic has already vetted for security work are covered too. Anthropic says the filter touches fewer than six in a hundred thousand sessions, and admits it will block some honest work, including people designing new cryptography.
>
> A cryptographer at Johns Hopkins tested it. Thirteen attack projects. Claude refused eleven and accepted none. Another lab's model accepted six. Google's said yes to ten.
>
> One professor's advice to colleagues: buy a twenty-two-thousand-dollar Mac and run your own.

**Who restricted what:**

| Lab | Written rule? | In the 13-project test |
|---|---|---|
| Anthropic | Yes, Dec 8. No new attacks, no exceptions. | Refused 11, accepted 0 (2 skipped) |
| "Another lab" | No. A promise of safeguards in the Dec 5 statement. | Accepted 6, declined 7 |
| Google | Nothing written. Reported to have paused its own research in November. | Yes on 10, conditions on 1 |

- **The rule (read directly).** Usage Policy, Dec 8, new section "Do Not Develop Cryptographic Attacks." It bars using Claude to "develop novel or improved methods to break widely used cryptography deployed in real-world systems." Allowed: "learning about, teaching, or explaining published work," implementing crypto, "designing new cryptographic schemes." [Usage Policy](https://www.anthropic.com/legal/aup)
- **The fine print (read directly).** It covers "attacks on today's standard algorithms, their post-quantum replacements, or the design of secure communication protocols." It applies "to all customers, including those in the Cyber Verification Program." Expected "to affect less than 0.006% of sessions." It "may block some non-violative work, including the design of new cryptography and math research that overlaps with it." [Changelog](https://claude.com/changelog/cyber-safeguards-cryptanalysis)
- **Who told the NSA (read directly).** Joint statement, Sat Dec 5: the labs "separately found weaknesses in some of the cryptography that protects the internet" while "testing unreleased models." The flaws "do not affect NIST's post-quantum standards and they aren't an immediate threat to the public." Both labs moved their own migration to "the first half of 2027." [Statement](https://www.anthropic.com/news/joint-statement-cryptography)
- **Did the NSA ask for it?** Anthropic told AFP the customer ban was not at the NSA's request (paraphrase, no direct quote). Reuters, the NYT and Axios, all on anonymous sources, say the government asked labs to pause this research and is weighing clearances and a "first look" at findings. [Reuters](https://www.koreajoongangdaily.com/business/nsa-weighs-curbs-on-ai-codebreaking/13009515) · [Axios](https://www.axios.com/2026/12/06/ai-encryption-nsa-slow-down-models)
- **What was found (anonymous).** NYT, Dec 7–8: an attack on elliptic curve cryptography, found in October, limited by one source to "a weaker version." It did not name Bitcoin's curve. Neither lab confirmed. [Decrypt](https://decrypt.co/384794/anthropic-openai-found-flaw-in-weaker-version-of-elliptic-curve-cryptography-report)
- **The test.** "CryptoScan," overseen by Matthew Green at Johns Hopkins, Dec 7–8. All three models agreed to review published attacks almost every time. Only the "take on a new attack" step split them. The tallies are our count from his raw data. His caveat: results "describe these prompts, not a model-wide refusal rate." [CryptoScan](https://bitsofwork.org/cryptoscan.html)
- **The critics.**
  - Paul Grubbs, Michigan, Dec 8: "Anthropic's announcement chills me to the bone." "The NSA could win the next Crypto War without firing a shot, all in the name of AI safety." His workaround: a Mac Studio that "currently costs $22,299." [Essay](https://web.eecs.umich.edu/~paulgrub/essay.html)
  - Lukasz Olejnik, Dec 8: "At best, this policy buys a brief, largely symbolic delay." He warns of "a two-tier science." [The Register](https://www.theregister.com/ai-and-ml/2026/12/08/anthropic-forbids-claude-from-being-used-to-conjure-hostile-math/5315434)
  - Christopher Soghoian, Dec 7: "There is no way to maintain a monopoly over math."
- **The defenders.** Microsoft's Brad Smith: "some dangerous AI uses should be put off limits to private parties." Zvi Mowshowitz thinks a pause buys "between a few months and a year or two."
- **Locked out on day one (one outlet, soft).** Dariia Porechna, a post-quantum cryptographer, was comparing work against her own team's SHA-256 paper and "got walled right away." Stefano Gogioso: "If you mention a wrong sentence, the entire session is poisoned." No counts of refusals or stalled papers exist. [Implicator](https://www.implicator.ai/anthropic-bans-claude-cryptanalysis-research/)
- **Last week's "new discrete-log paper" (Ep 26, 6:51).** Most likely "A Subexponential Time Algorithm for Elliptic Curve Discrete Logarithm," eight authors from Bochum, on ePrint Dec 3. Its own abstract: the point where it beats today's best attack "lies far beyond the group sizes of deployed curves." Steven Galbraith: "The method has no impact on real-world systems." Nobody has tied it to the NSA advisory. [ePrint 2026/3187](https://eprint.iacr.org/2026/3187)
- **The precedent.** Anthropic's own help page lists "research biology and cryptanalysis" together as areas no access tier unlocks. Math now gets the bioweapons treatment. The 1990s version was export controls and the Clipper Chip, which failed.
- **Analogy:** the locksmith school found a master key, told the police, and then banned lock-picking class for everyone, including the locksmiths.
- **Callbacks:** Ep 26 6:51 ("models that refuse"); Ep 26 30:01 (the white pill: AI invents better cryptography, which the rule still allows); Ep 18 (the "AI breaks cryptography" scare).
- **Debate:**
  1. **Jackson:** one lab bans it for everyone, another has no written rule, Google's model said yes ten times. Does the ban protect anyone, or just move the work?
  2. **Tyler:** Bitcoin trusts its curve because anyone can attack it in public. If only the NSA and two labs know what was found, how does Bitcoin decide how fast to move?
  3. **Chris:** is math as dangerous as pathogens? And who should get an exception: cleared US citizens, or anyone with a university email?
- **Do NOT say:** "frontier companies banned crypto research" (one lab, new attacks only); another lab or Google banned it too; the NSA ordered the ban; researchers need a clearance now (reportedly weighed); verified researchers are exempt (the opposite); "0.006% false-positive rate" (it's sessions affected); elliptic curves or Bitcoin's curve are broken; the discrete-log paper breaks Bitcoin or is what the NSA found; cryptographers are fleeing to open models (anecdote); Gogioso or Porechna were banned (blocked in a session); any Matthew Green quote (only his data); the other lab by name.

**Clip question:** "An AI lab just banned code-breaking research for everyone. Its model refused 11 of 13 projects. Google's took 10. Does that protect anybody?"

### F — Perp of Fortune + the Bitcoin flip (≤4 min, ~17:40)

- Pick an opener from the [five reusable Perp of Fortune intros](../../perp-of-fortune-intros.md). Read the disclosure before the bit.
- **Ep 26's record:** long Cloudflare 10×, +$0.94 at the close. The Bitcoin flip had not settled when the show ended. Say how it landed. (Ep 25's flip won $38; Ep 26 corrected that on screen.)
- **Suggested position:** `xyz:MU` (Micron), small. Catalyst: fiscal Q1 earnings Thu Dec 17 after the close, the same day Commerce Secretary Lutnick is due at the Senate on chip exports. Direction is the hosts' call. Fallback: `xyz:ORCL` into Oracle earnings Mon Dec 14. Continuity option: `xyz:ANT` into the Dec 15 lockup step.
- **The flip:** same hourly market. One flip, no averaging down. Resolve it on tape.
- Caption and title for any perp short carry the P&L.

### E — Ethereum and proof of stake (Chris, ≤6 min)

**Shape:** Chris reads the script (55 s), the three locks, why staking is different, what the Foundation did, debate.

**Read this (Chris), 55 seconds:**

> Last week the NSA said hurry. This week Ethereum said war.
>
> Ethereum uses more of this math than Bitcoin. Your wallet uses the same curve Bitcoin does. The validators that run the chain use a second curve. The data that rollups post uses a third trick built on that second curve.
>
> Justin Drake at the Ethereum Foundation says AI found a better attack on elliptic curves, no quantum computer needed. He says the runtime isn't public and his numbers are guesses. Vitalik says the validators' curve is "no longer comfortably safe."
>
> Then the Foundation acted. On Sunday it said a curve that Tornado Cash depends on should be treated as insecure, and told users to withdraw.
>
> Here's why proof of stake is different. Bitcoin miners just hash. Ethereum's 700,000 validators sign every few minutes, so all their public keys are already out there.
>
> The fix: rebuild on hashes. Accounts first, target March. Validators, no date yet.

**The three locks (plus one):**

| Part | Math | If it weakens | How fast it swaps |
|---|---|---|---|
| Your account | secp256k1, same as Bitcoin | Any account that has ever sent can be signed for | Next fork (Hegotá), target Q1 2027 |
| Validators | BLS12-381 | Forged votes, honest validators slashed, maybe a false final chain | No date. Test network only. |
| Rollup data (KZG) | BLS12-381 plus a 2023 setup ceremony | Fake data commitments | Planned, no date |
| Privacy apps, many zk proofs | BN254 | Forged proofs: a fake withdrawal | Fixed contracts can't swap. Users have to leave. |

- **Drake, Dec 3.** "Dear blockchain industry, we are in cryptographic war mode." "Do not panic. Do not rush." "Frontier mathematical superintelligence has found an improved classical attack on elliptic curve discrete log." "No quantum computer required." "Unfortunately the attack runtime is not public." His numbers are "speculative best guesses." "If you hold less than $10M in assets, no action is currently required." [The Block](https://www.theblock.co/news/ecosystems/2026-12-03-solana-ethereum-major-blockchains-advance-post-quantum-roadmaps-fresh-cryptography-scares-449707)
- **The Foundation's warning (read directly), Dec 6.** BN254 "should now be treated as insecure, including against classical, non-quantum attackers." Tornado Cash users should "calmly withdraw their funds in the coming weeks." "Ethereum L1 is not at risk." The post doesn't mention AI. [EF blog](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- **The run.** About 19,889 ETH left Tornado's four ETH pools in roughly 14.5 hours, against 884 in the same stretch before (one outlet; check before airing). [OnchainBeat](https://onchainbeat.com/news/2026/12/ethereum-foundation-warns-bn254-curve-is-now-insecure/)
- **Vitalik, Dec 6.** The validator curve is "maybe within nation-state reach, in any case no longer comfortably safe." "The entire roadmap has been reworked over the past five weeks or so." He wants labs to disclose "the target and severity of the currently known attacks." [The Block](https://www.theblock.co/news/defi/2026-12-06-vitalik-buterin-says-cryptography-behind-ethereums-validators-is-no-longer-comfortably-safe-450816)
- **War mode, officially (read directly), Dec 8.** "Until Ethereum is post-quantum on Mainnet, the EF is in war mode." The Foundation favors shipping Hegotá "on Mainnet in Q1 2027." That covers user accounts only. The validator plan is "currently being explored." [EF blog](https://blog.ethereum.org/2026/12/08/pqai-2)
- **What got bumped.** Dec 3: client teams agreed to pull FOCIL, the anti-censorship feature, out of the fork to make room. The old target for all of this was late 2028.
- **Why staking is different.** About 44.5M ETH is staked across about 700,000 validators, and every validator's public key is on chain and online. A Bitcoin coin that has never spent hides its key. No validator does. Mining is hashing, which this news doesn't touch.
- **Pushback.** Ledger's CTO called Vitalik's numbers unreviewed. Potuz objected to steering "based on rumors." Ethlabs called the government's secrecy "a big comms failure," and one of its researchers said "there's no reason to believe that anything is broken at the moment."
- **Everyone else.** Solana promises post-quantum signing on mainnet by end of Q1 2027 and consensus by end of 2027. Algorand has shipped the most (optional Falcon accounts since August) but its consensus isn't covered.
- **Stablecoins.** Circle said Dec 3 its upgrade covers USDC and its cross-chain bridge, "chain by chain." Tether has only talked about Bitcoin. Last week's "issuers pick the winning fork" (Ep 26, 30:40) is still theory: no issuer has said which fork it would honor.
- **"The Justin Drake apology form" (Ep 26, 27:57).** We could not find it. Whoever saw it, bring the link.
- **Callbacks:** Ep 26 27:57 and 30:40; Ep 20 (Vitalik's "paranoid mode").
- **Debate:**
  1. **Chris:** if Ethereum's accounts are fixed a year before its validators, is USDC safer there or on a chain that promises both? Should issuers say now which fork they'd honor?
  2. **Tyler:** proof of work never trusted a signature to make a block. Best argument for it in years? Or does a four-month fork beat drafts with no dates?
  3. **Jackson:** Vitalik wants the labs to say what and how bad. Should a lab tell an open-source project before it tells the NSA? Is "war mode" on rumors leadership or panic?
- **Do NOT say:** anyone has shown a working attack on any of these curves; Ethereum is broken or validators are compromised; the Foundation's BN254 post blames AI; "Ethereum will be quantum-safe in March" (accounts only, scope not final); FOCIL was formally dropped (agreed, not ratified); Vitalik's emergency rewind fork is new (it's from 2024); issuers chose a fork; the staking exit queue grew because of this; "88 million ETH is at risk" (a tracker's label, undefined); any price; any lab named as the source other than Anthropic.

**Clip question:** "Bitcoin has one lock to change. Ethereum has three, and 700,000 validator keys are already public. Which chain is in more trouble?"

### L — Layer-2 series, entry four: Ark and Cashu (Tyler, ≤7 min)

**Why together:** both give you instant bitcoin payments with no Lightning channel. Ark keeps your exit. Cashu gives it up and buys privacy. Start on the loss, then explain. Record each 90-second explainer as a clean standalone take. Written for Ep 24, 25 and 26 and never recorded; rechecked Dec 9.

- **The stakes, Ark, updated.** Oct 5: an attacker took 0.75 BTC of Second's own liquidity. There is still no postmortem; the blog's newest post is Oct 14. But a design note dated Dec 1, shipped in the Dec 9 release, says it: "In October we lost money. A bug meant the server did not check that the server pubkey a client specified was its own." And: "This protocol was hard to analyze and we kept patching it." No amount, no date, no timeline. [Design note](https://gitlab.com/ark-bitcoin/bark/-/blob/server-0.9.1/docs/adr/2026-12-01-better-board-protocol.md)
- **Also in the Dec 9 release.** A second bug from the same outside researcher: a server could list one coin twice, pay part of an invoice and still collect. No loss reported. And an expiry fix described in their own words: "A wallet offline past a VTXO's expiry lost its bitcoin." Wallets now refresh about a day and a half before expiry. [Changelog](https://gitlab.com/ark-bitcoin/bark/-/blob/server-0.9.1/CHANGELOG.md)
- **Ark in 90 seconds.** A shared bus to the blockchain. An operator gathers lots of people's payments into one Bitcoin transaction. Inside it, each person holds a coin with a pre-signed escape hatch: a way back to the main chain without asking anyone. Payments on the same operator are instant. Three catches: the coins expire and your app has to come online to refresh them; the operator fronts the money, so the operator is the one who gets robbed; and using the hatch alone costs on-chain fees.
- **Three versions.** Arkade: public beta, no usage numbers. Second's Bark: on mainnet since Jun 9. Lightning Labs' Wavelength: open to everyone since Oct 23, still capped at 300,000 sats an account and 50,000 a coin; stablecoins "coming soon." [Wavelength](https://wavelength.money/)
- **Cashu in 90 seconds.** Digital cash with a bank in the middle. You send bitcoin to a mint and it hands you tokens that sit on your phone. The mint signs them blind, like signing an envelope without seeing the letter, so it can't tell who it gave a token to or who paid whom. Paying is handing over a token. Cashing out is handing one back. The mint holds all the bitcoin.
- **The stakes, Cashu.** The mint can walk off, or print more tokens than it holds, and nobody outside can check. No mint rug, loss or regulator action turned up for 2026. The failures are still wallet bugs: the Rust mint shipped three fixes in six days, one for a restore bug that "could make reserved or pending proofs spendable again." [CDK v0.18.5](https://github.com/cashubtc/cdk/releases/tag/v0.18.5)

| | Ark | Cashu |
|---|---|---|
| Can you leave alone? | Yes, before your coin expires, paying on-chain fees. | No. The mint redeems or nobody does. |
| Private from the operator? | No. | Yes. |
| Who holds the money? | You, through pre-signed exits. The operator fronts liquidity. | The mint, all of it. |
| What expires? | Your coins: about 2 weeks on Wavelength, 3 days for a fresh Bark deposit. | Nothing on-chain. |
| Worst 2026 event found | Second: 0.75 BTC of operator money. | None with a number. |
| This week's problem (B) | Exits are shared signatures. The new hash signature can't do those. | The blind signature is on Bitcoin's curve. No replacement exists. |

- **The tie to B, new.** Both rest on the same 256-bit curve. Nobody has written the Ark or Cashu analysis; these two lines are sourced, the rest is ours.
  - ZmnSCPxj, Dec 9, on the new design: "SHRINCS is simply a no-go with what cryptographers would call 'multisig'." Ark exits are that kind of shared signature.
  - calle, who builds Cashu, is the "NACK. this is too close to confiscation" in B.
  - Our read, say "we think": Ark coins expire every few days or weeks, so every refresh is a chance to move to new locks. Ark could migrate faster than cold storage. Cashu's mint can rotate keys, but there is no standard quantum-safe blind signature to rotate to.
- **Series status lines.** Liquid: nothing says federation peg-outs reopened. Utexo still hasn't launched on mainnet. Lightning: security releases for Eclair and a fund-loss fix in LDK; no funds reported lost. [Optech #434](https://bitcoinops.org/en/newsletters/2026/12/04/)
- **Grades:** Tyler picks two letters. Ranked against Spark (Ep 17), Lightning (Ep 19), Liquid (Ep 23), witness encryption (Ep 26). Is Cashu a layer two at all? Its own developers call it custodial ecash. Tyler rules.
- **Debate:**
  1. **Tyler:** Ark passes the exit test only if your phone wakes up before the coin expires, and Second just wrote that a late wallet "lost its bitcoin." Pass, pass-minus, or fail?
  2. **Chris:** a company that says "we kept patching it" two months after a loss, in a code repo, not a blog. What do you require: a postmortem inside 60 days, proof of reserves, both?
  3. **Jackson:** Wavelength is pitched at AI agents, capped and auto-refreshing. Cashu tokens fit an agent paying per call, but the mint holds everything. Which wallet do you hand an agent?
- **Do NOT say:** Second published a postmortem (it's a design note with no amount); the note confirms 0.75 BTC or Oct 5; Second or Bark users lost funds (the expiry line describes the risk the fix closes); the Bark wallet 0.9.1 is out (server and library only); Wavelength raised its cap, supports stablecoins or left alpha; Arkade left beta or has a user count; Cashu is non-custodial; the mint can see your payments; a mint rugged users this year; anyone has a quantum-safe Ark or Cashu design; Liquid peg-outs reopened; Utexo launched; a dollar value for the 0.75 BTC.

**Clip question:** "Two ways to hold bitcoin on your phone. In one you can always leave, and the operator sees everything. In the other nobody sees anything, and the operator holds all the money. Which do you pick?"

### S — Spellbreaker (Jackson, ≤5 min)

**The premise, corrected:** the release is real, but it's "Spellbreaker," and it is not classic abliteration. It's a solo open-source project, not a company. And it's small: 47 GitHub stars.

**Read this (Jackson), 50 seconds:**

> When a lab trains a model to say "I can't help with that," that habit isn't one rule you can delete. But a couple of years ago researchers found it mostly points one direction inside the model's math. If you have the weights, you can file that direction off. That's abliteration.
>
> Picture a car with a speed limiter from the factory. The closed labs keep the car in their garage. You just get rides. Open weights means they hand you the keys and the engine. Abliteration is a mechanic pulling the limiter.
>
> The problem: the new reasoning models kept putting the limiter back. They'd think it over and talk themselves into saying no.
>
> Spellbreaker retrains a small part of the model so it stops doing that. Ben Carman says his version of Alibaba's new model went from refusing 89% of his test prompts to 1.6%. And scored a little higher on a science test.

| Model | Refusals, before → after | Quality claim |
|---|---|---|
| Qwen4-35B (Alibaba, Dec 4) | 89.3% → 1.6% | Science benchmark 88.4% vs 86.9% stock |
| Inkling 2 Small | 87.2% → 1.1% | 0.65% average weight change |
| Inkling 2 Mini | 91.0% → 6.32% | — |

- **Who and when.** Ben Carman (benthecarman). His uncensored Qwen4 went up Dec 4, the day Alibaba released the model. The write-up, "How Spellbreaker works," went up Dec 8. Free code, open licenses, no paid service. All numbers are his own, from single runs. [Write-up](https://spellbreak.ai/blog/how-spellbreaker-works/)
- **His words (copy from the post before quoting).** "By the time it hits `</think>`, it has talked itself right back into refusing or deflecting."
- **What's different.** Classic abliteration deletes one direction and trains nothing. Spellbreaker trains a small add-on and also goes after polite dodges, not only flat refusals. In his test the best-known older tool still refused 53.9%.
- **For Jackson (read directly): it's a LoRA.** A low-rank adapter on the attention projections only (`q_proj`, `k_proj`, `v_proj`, `o_proj`), then merged back into the weights "in seconds." Everything else stays frozen: "every single MoE expert, embedding, norm, and output head," plus the attention gate. Two tricks: after each step the adapter is forced perpendicular to a "benign" subspace, so it "effectively stays asleep on normal prompts"; and training uses preference pairs (comply over refuse) that stop pushing once compliance wins by a set margin. Two rounds, the second trained "fresh from the untouched base model." Rank and alpha aren't published. Same family of method as the Ep 25 laptop fine-tune, pointed at refusals.
- **The size.** 47 GitHub stars; about 40,000 downloads of the main file. The big number belongs to someone else: another uncensored Qwen4 copy reportedly hit ~1.88M downloads against ~102,000 for Alibaba's official weights within two days (one blog; verify).
- **The sponsor.** Maple AI paid for part of the compute and hosts one of the models on confidential-computing GPUs. That's the one enclave line this week. Maple markets it for "security research, pentesting and red-teaming."
- **Willingness, not skill.** Maple's numbers: the uncensored model answered 100% of 1,000 attack-technique prompts against 12.7% stock. On hacking benchmarks it barely moved: 91.0% against 93.6% on one. Maple: "Neither Ben nor Maple tuned Inkling 2 Small for cybersecurity." [Maple](https://maple.ai/blog/inkling-2-small-uncensored)
- **The tie to X.** We found nobody saying on record that they use uncensored open models for code-breaking research. And the best open model is roughly a quarter to half a year behind the frontier, wider on hacking.
- **The other direction, same week.** Dec 7: MiniMax, a Chinese lab that ships open weights, said it is holding back the weights for its new M4 and gating code-breaking features to vetted institutions. Its safety head, via press: "Once a model's cryptanalysis capabilities exceed a certain threshold, access to them must be limited." You can't file the limiter off weights you never get. [ForkLog](https://forklog.com/en/minimax-limits-ai-model-access-over-cryptography-concerns/)
- **No response found** from Alibaba, Thinking Machines, Hugging Face or any regulator.
- **Callbacks:** Ep 25 (Jackson's laptop fine-tune of the same model family); Ep 26 41:56 (Amazon's open-weight model); Ep 22 (LLM neurosurgery); Ep 21 (open models phoning home).
- **Debate:**
  1. **Jackson:** if the uncensored copy out-downloads the official one, is safety training on open weights a feature or a formality?
  2. **Chris:** uncensoring changes willingness, not skill. Harmless, then? Or does that make MiniMax right that the only real control is not releasing?
  3. **Tyler:** X says the labs lock cryptographers out. Is this the answer, or is a six-month-old model with no limiter still six months old?
- **Do NOT say:** "Spellbreak" is a company or a paid API; it's classic abliteration; it went viral; it unlocks hacking or code-breaking skill; anyone uses these models for cryptanalysis on record; any lab or Hugging Face responded; MiniMax "broke encryption" (unverified, and they were candidate algorithms, none adopted as standards); how to do it beyond the car analogy; Carman's Bitcoin background until someone confirms it (the desk had it from memory: Mutiny Wallet co-founder).

**Clip question:** "A lab trains its AI to say no. A guy on the internet trains it back to yes in an afternoon. Whose model is it?"

### A — The agent that hacked production (Chris, ≤3 min)

Every line here is via press. Read Hex's own Dec 7 post before taping.

- **What.** Hex.pm is the package registry for the Elixir and Erlang languages. On Nov 23, six of its production servers ran an attacker's commands for 13 minutes. Hex patched two minutes later.
- **Who.** The Dec 7 postmortem by maintainer Eric Meadows-Jonsson says all 69 exploit requests came from a security researcher's AI agent. It was meant to attack a local copy. It hit production.
- **The bug.** Severity 10 out of 10. Any unauthenticated request could run code. It had been exposed for about ten years.
- **The damage.** A cluster secret leaked. No evidence of database or user-data access. A 76-second manual session left no record, so Hex still advises resetting passwords and two-factor. The researcher's report said nothing touched the live site. Hex's logs say otherwise.
- **Why it's ours:** Ep 24's "AI coding tools as the way in," with the agent as the one holding the crowbar. And it found a real ten-year-old hole.
- **Debate:** Chris: who's liable, the researcher, the agent's maker, or nobody since nothing was stolen? Jackson: the agent found a real 10-out-of-10 bug. Net good? Tyler: would you let one near a Lightning node?
- **Do NOT say:** user data or packages were tampered with; the researcher acted in bad faith; which AI product the agent ran on (not reported); any quote from the postmortem until someone reads it.
- [Cybersecurity News](https://cybersecuritynews.com/ai-agent-hacks-six-hex-pm-servers/)

**Clip question:** "A security researcher told his AI agent to hack a practice copy. It hacked the real thing. Whose fault is that?"

### D — Agentic commerce: four banks and a regulator (Chris, ≤3 min)

- **The peg, Reuters, Dec 7.** Rohit Chopra, the former consumer bureau director, now running California's Business and Consumer Services Agency, "is looking into whether" big banks are unfairly putting AI-agent losses on customers. "I am concerned the banks are trying to pass off on consumers a liability that should be the banks' or the AI provider's." "Other states are going to look at this too." Not a formal probe. [Reuters via The Star](https://www.thestar.com.my/tech/tech-news/2026/12/07/us-banks-face-pushback-on-efforts-to-shift-liability-for-ai-agents-to-consumers)
- **It's four banks now.** JPMorgan (October), Bank of America (November), Citi and Wells Fargo all have agent clauses. Bank of America still allows agents for card purchases.
- **Wells Fargo's text (read directly; unchanged).** "Your use of any AI Agent is AT YOUR OWN RISK." The agent's actions "are deemed to have been initiated and authorized directly by you, without further verification." You're responsible even for "the AI Agent exceeding the authority granted by you." [Wells Fargo](https://www.wellsfargo.com/online-banking/online-access-agreement/)
- **The number.** $500: the usual legal cap on what you owe for an unauthorized transfer. The clauses are written to put agent purchases outside it. One consultant: "In practice it gives a bank a way to deny almost any claim."
- **Why they're bracing (unchanged).** Visa's test: about 43% of agent shopping runs failed, and in over half the failures the agent bought something anyway.
- **The gap.** An Accenture survey: 74% would trust an AI agent over their best friend to buy for them. Only 9% are open to fully hands-off shopping. Under 1% of holiday-weekend purchases were made by agents. [Fortune](https://fortune.com/2026/12/07/ai-shopping-agents-black-friday-accenture-song-oteh-arm-badani-brainstorm-ai/)
- **Still no victim.** Nobody found who lost money to an agent. Closest: in a Dec 4 field test, an agent asked for one brand of running shoe bought another.
- **Callbacks:** Ep 25 31:31–38:44; A, today.
- **Debate:**
  1. **Chris:** the banks say it's on you. A stablecoin wallet has no chargeback at all. Is a capped agent wallet safer than your bank login?
  2. **Jackson:** who should eat it: the customer, the bank, or the AI company?
  3. **Tyler:** 74% trust the agent, 9% let it buy. Which number is lying?
- **Do NOT say:** California opened a formal investigation; Citi's or Bank of America's exact wording (paraphrased by Reuters); any bank bans agents; the $500 rule definitely doesn't cover agents (unsettled); a named person lost money to an agent; Amazon "won" against Perplexity (an early ruling on one claim).

**Clip question:** "Four big banks say if your AI agent loses your money, it's your problem. Would you still hand it your login?"

## Prepared bench (each opens on the victim)

Pull in this order if a block runs short.

- **M — AI food photos on menus (Jackson, 4 min).** Unrecorded in Ep 26; the full write-up is [Ep 26 segment M](../ep26/prep-guide.md). The peg is now ten days out: Pennsylvania's law starts Dec 21, up to $3,000 a violation, no intent needed. Nothing new on menus specifically, and no regulator has acted. Last week it would still be a tease; after Dec 21 it's stale.
- **Latitude.sh: hackers inside the host of about one in seven Solana validators.** Megaport's Dec 9 filing: 20 servers at its Latitude.sh unit accessed, 5 compromised. About $1.17B of SOL is staked with validators on that hardware (stake, not money shown at risk). Researcher Chaofan Shou says his team lost close to $1M and that the attacker used AI agents to hunt for keys; Megaport has confirmed no theft. Chris's block; pairs with A. [Cointelegraph](https://cointelegraph.com/news/megaport-confirms-5-latitudesh-servers-compromised-amid-crypto-theft-reports)
- **ApeChain came back and deleted the thief's coins.** Dec 8: the chain restarted after six days, and the attacker's wallet went from 130.4M APE to zero with no transfer. The 138M already bridged out is gone; Yuga says it will refill from its treasury. Tyler: rescue or rollback? Don't say the money was recovered, and no token price. [BSCN](https://bsc.news/news/apechain-restarts-attacker-130m-ape-wiped)
- **Chainflip, Part 3 (Ep 25 and 26 follow-up).** Dec 7: "An attacker who gains access to the engine process gains access to the keys." Every validator moves to new hardware and rotates every key. Still no recovery fund size, nothing paid, no relaunch date. [Chainflip](https://chainflip.io/blog/incident-report-vault-exploit-21-november-2026-part-3)
- **Praxis (Ep 26 follow-up).** Still unbroken, still unreviewed. David Tse to The Block, Dec 9: "Time and study first: other researchers trying to break it, and results at higher security levels." A quantum-safe version is an open question. [The Block](https://www.theblock.co/news/ecosystems/2026-12-09-david-tse-bitcoin-encryption-scheme-praxis-452558)
- **Nvidia (Ep 23 and 26 follow-up).** Dec 3: Huang told Senate Banking that Nvidia chips have been smuggled into China, his first public admission. Lutnick is due Dec 17. Get a full quote from the hearing before using one. [CNBC](https://www.cnbc.com/2026/12/03/jensen-huang-senate-testimony-takeaways.html)
- **Anthropic's lockup, Dec 15.** Up to about 303M shares can be sold from Dec 15 (tracker sites, not the filing). It's also a perp option. Same disclosure as X.
- **Hyperliquid says it's going post-quantum.** Dec 4: a plan due Q1 2027, no algorithm named. No primary post found; one line in F at most, no token price.
- **Tyler vs. Google (Ep 26 follow-up).** New suspensions kept showing up on Google's coding-tool forum Dec 4–8; one paying user still locked out five days after appealing. Tyler: any reply to yours?
- **"Delete the model."** Dec 7: the New York Times sued SpaceX's AI unit and asked the court to destroy Grok models trained on its work. Don't quote a damages figure; sources conflict.
- **USD1 (Ep 26 bench).** Nothing new from the regulator. Its stablecoin rule is final and starts Jan 18.
- **Bebop.** Dec 5: about $5.3M taken from two market makers, cause disputed, no postmortem. Third-hand.
- **Upcoming:** Oracle earnings Dec 14 · Anthropic lockup step Dec 15 · Micron earnings and Lutnick at the Senate Dec 17 · Chainflip's hardening target ~Dec 21 · Pennsylvania's AI ad law Dec 21 · new NSA purchase rule Jan 1 · stablecoin law Jan 18 · Bitcoin's draft BIPs by end of January.

## Evergreen bench

- **Layer-2 series:** Spark (Ep 17) · Lightning (Ep 19) · Liquid (Ep 23) · witness encryption (Ep 26) · **Ark and Cashu (slotted a fourth time; Jackson named it again)** · next: RGB when Utexo ships.
- **Secure enclaves:** retired until mid-December. One line allowed in S (Maple's hosting). Eligible again from Ep 28.
- **Open vs. closed weights:** paid in S (Spellbreaker against MiniMax holding back M4) and X debate 1. Needs a new peg after this airs.
- **Agentic commerce:** standing. Aired Ep 25, not recorded Ep 26.

## Host pre-read / before recording

- **Everyone (10 min):** the [Dec 8 changelog](https://claude.com/changelog/cyber-safeguards-cryptanalysis), the [Bitcoin design post](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338) (first post only), the [Foundation's BN254 warning](https://blog.ethereum.org/2026/12/06/bn254-security-warning).
- **Jackson:** rehearse the B and X scripts twice; pick the cold-open beats and the title; decide whether A stays or M comes off the bench; say the disclosure line in X; confirm the laptop fine-tune callback in S is the same model family.
- **Chris:** rehearse the E script; check the Tornado outflow on a dashboard; read Hex's own Dec 7 postmortem and pull one quote; read the Reuters piece on reuters.com and confirm Chopra's title.
- **Tyler:** read the design thread through the Dec 9 replies and have a position on the tripwire and on secp256k1 coming back; rehearse the Ark and Cashu explainers to 90 seconds each; open Second's design note yourself; pick two grades; check Optech's Dec 11 issue (not out when we checked); bring the "apology form" link if it was yours; confirm whether Ben Carman is the Mutiny Wallet co-founder.
- **Whoever runs the perp:** bring last week's flip result; confirm `xyz:MU` and its leverage cap in the app; place the flip in a market that resolves before the close; confirm the dashboard share starts before the perp.
- **Unverified, check before quoting:**
  - X: the second line of the policy (the fetch paraphrased it); the 11 / 6 / 10 tallies (our count of the raw data, as of Dec 8; ten of Claude's refusals are stamped Dec 7, a day before the rule went public); Porechna and Gogioso (one outlet); the AFP paraphrase; every anonymous NSA detail (Reuters, NYT, Axios); which discrete-log paper the hosts meant last week.
  - B: Back's posts and the 2028 line (search snippets); the custodian group's statement (press; date given as Dec 6 or 7); the 19,300 figure (one firm's trace; "about nineteen thousand" is safe); the reuse percentages (one analyst); the block-space math (one forum poster); whether the thread moved after Dec 9.
  - E: Drake's and Vitalik's posts (via The Block, not X); the validator count (live page, no timestamp; "about 700,000"); the Tornado outflow (one outlet); the FOCIL decision (may be ratified by Friday); the core-dev call notes (machine-generated).
  - L: the 0.75 BTC, the Oct 5 date and "no user funds" (Second's X thread via search); Wavelength's fee and renewal period (not on the current site); the quantum lines marked "we think."
  - S: Carman's quotes (via a fetch summary); the 1.88M vs 102K downloads (one blog); the license (the post and the repo disagree; the repo says MIT); the MiniMax quote (via secondary; find the SCMP original); the open-model gap (secondary).
  - A: everything.
  - D: Citi's and Bank of America's terms (Reuters paraphrase); the Fortune survey numbers (relayed).
  - Bench: Shou's $1M and "agents hunting keys"; ApeChain's restart details (one outlet's chain read); Hyperliquid's plan (no primary); Bebop.
- **Fact guardrails:** no BTC price or ETF numbers anywhere, including the miner story and the perp wrap; no OpenAI by name, no Chainalysis; no employer names and no custodian member list; no buy or sell calls; nobody has shown a break of any curve in use; Bitcoin has not adopted anything; one lab has a written rule, not "the labs."
- **Close:** perp and flip result, one prediction each. Tease only what a host claims: Bitcoin's draft BIPs by end of January, Ethereum's validator plan, whether another lab writes the rule down, Micron and Lutnick on Dec 17.
