# Worked example: one idea through the whole flow

The scenario is illustrative. The user replaces it with a real story and real proof, or frames it as "imagine this".

## Intake result (confirmed brief)
```
Making: LinkedIn post + 8-slide carousel | Reader: junior devs and founders building payments (intermediate)
Promise: they will know the one idea that stops double charges | Goal: trust | CTA: save this before your next checkout build
Angle: Story | Proof: a log of two requests sharing one key and one charge (user's own test)
Voice: direct, warm, dry humour, no emoji | Modules: post, carousel
Constraints: under 250 words, no company names, publish Tuesday
```

## Hook options (5) and the pick
1. A customer tapped Pay twice. The app charged them twice.
2. The bug was not in the code. It was in a slow network.
3. One header stops double charges. Most checkout builds skip it.
4. Can you spot why this payment ran twice?
5. I found out about a double charge from a customer's WhatsApp message.

**Pick: 1.** It is a concrete scene, under 12 words, and the payoff (idempotency key) answers it directly.

## Draft (LinkedIn, about 150 words)
```
A customer tapped Pay twice. The app charged them twice.

Slow network. No reaction on screen. So they tapped again.
Nobody was at fault, and the customer was still out of money.

The fix is a unique key per payment attempt:
1. Generate the key when the checkout opens.
2. Store it with the result.
3. Check it before charging. Same key, return the first result, move no money.

Here is the log from my test: two requests, one key, one charge.
[attach log screenshot]

Safe to press twice has a name: idempotent.

Save this before your next checkout build.
Have you shipped a payment flow without it? What happened?
```

## Why it passes
- One idea, one goal (trust), one CTA (save). Hook is a scene, not a claim.
- Beats linked by cause: slow network, so they tapped, so they were charged twice.
- Proof is the user's own log; nothing invented. Trade-off line to add if the user has one: "Keys need storage and an expiry; short-lived keys keep the table small."
- Lint result: no AI-tell phrases, grade 4, two em dashes or fewer.

## Carousel (8 slides)
1 Hook | 2 The problem | 3 to 5 the three steps | 6 Proof (log) | 7 Takeaway: "Safe to press twice is idempotent" | 8 CTA: save this. Each slide 30 words or fewer; one master template.

## First comment and follow-up
"Link to the test repo and the exact header name I used: [link]." Follow-up question: "Which payment provider do you use, and does it support idempotency keys?"
